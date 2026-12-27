"""TFWR 的 Windows 命令生命周期。每个命令独占一个作业，进程退出时由内核回收后代。"""
import base64
import ctypes
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time


MAX_SECONDS = 300


def own_process_tree(exclusive=None):
    if os.name != 'nt':
        return
    from ctypes import wintypes as w

    class BasicLimits(ctypes.Structure):
        _fields_ = [('process_time', ctypes.c_longlong), ('job_time', ctypes.c_longlong),
                    ('flags', w.DWORD), ('minimum', ctypes.c_size_t), ('maximum', ctypes.c_size_t),
                    ('active', w.DWORD), ('affinity', ctypes.c_size_t), ('priority', w.DWORD),
                    ('scheduling', w.DWORD)]

    class ExtendedLimits(ctypes.Structure):
        _fields_ = [('basic', BasicLimits), ('io', ctypes.c_ulonglong * 6), ('memory', ctypes.c_size_t * 4)]

    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    if exclusive:
        # 用非继承的内核句柄串行化独占阶段。进程被强杀也不会留下磁盘锁。
        kernel.CreateMutexW.argtypes = (w.LPVOID, w.BOOL, w.LPCWSTR)
        kernel.CreateMutexW.restype = w.HANDLE
        if not kernel.CreateMutexW(None, False, 'Local\\TFWR-' + exclusive):
            raise ctypes.WinError(ctypes.get_last_error())
        if ctypes.get_last_error() == 183:  # ERROR_ALREADY_EXISTS
            raise SystemExit(f'另一批 {exclusive} 正在运行，请等它结束再启动。')
    kernel.CreateJobObjectW.restype = w.HANDLE
    kernel.SetInformationJobObject.argtypes = (w.HANDLE, w.INT, w.LPVOID, w.DWORD)
    kernel.AssignProcessToJobObject.argtypes = (w.HANDLE, w.HANDLE)
    kernel.CloseHandle.argtypes = (w.HANDLE,)
    job = kernel.CreateJobObjectW(None, None)
    if not job:
        raise ctypes.WinError(ctypes.get_last_error())
    # 先把当前控制进程放入作业，后续子进程从创建起就属于它。唯一的句柄不继承，
    # 由 Windows 在控制进程退出时关闭。主动提前关闭会同时终止控制进程自身。
    limits = ExtendedLimits()
    limits.basic.flags = 0x2000 | 0x20  # KILL_ON_JOB_CLOSE | PRIORITY_CLASS
    limits.basic.priority = subprocess.BELOW_NORMAL_PRIORITY_CLASS
    if not (kernel.SetInformationJobObject(job, 9, ctypes.byref(limits), ctypes.sizeof(limits))
            and kernel.AssignProcessToJobObject(job, -1)):
        error = ctypes.WinError(ctypes.get_last_error())
        kernel.CloseHandle(job)
        raise error


def run_command(parent_pid, payload):
    import _winapi

    shell = Path(os.environ['SystemRoot']) / 'System32/WindowsPowerShell/v1.0/powershell.exe'
    parent = _winapi.OpenProcess(_winapi.SYNCHRONIZE, False, parent_pid)
    try:
        own_process_tree()
        if _winapi.WaitForSingleObject(parent, 0) == _winapi.WAIT_OBJECT_0:
            return 130
        child = subprocess.Popen([str(shell), '-NoProfile', '-NonInteractive', '-EncodedCommand', payload],
                                 stdin=sys.stdin, stdout=sys.stdout, stderr=sys.stderr,
                                 creationflags=subprocess.CREATE_NO_WINDOW)
        # 父终端被 manage_task 结束时，即使辅助进程仍在，也立即结束整个命令。
        deadline = time.monotonic() + MAX_SECONDS
        while (remaining := deadline - time.monotonic()) > 0:
            try:
                return child.wait(timeout=min(0.25, remaining))
            except subprocess.TimeoutExpired:
                if _winapi.WaitForSingleObject(parent, 0) == _winapi.WAIT_OBJECT_0:
                    return 130
        sys.stderr.write(f'TFWR 命令超过 {MAX_SECONDS} 秒，终止进程树。\n')
        return 124
    finally:
        _winapi.CloseHandle(parent)


def hook(event):
    if os.name != 'nt':
        return {}
    args = event['toolCall']['args']
    key = 'CommandLine' if 'CommandLine' in args else 'commandLine'
    command = args[key]
    # 已被全局守卫或本守卫包装过时跳过，避免双层套娃。
    if re.search(r'command_job(?:_guard)?\.py', command, re.I):
        return {}
    # 实机批次与 PiDesk 零 CPU 异步监听可能持续数小时。仅放行固定入口和简单参数，组合命令仍受限。
    if re.fullmatch(
        r'(?:\s*(?:py|python)(?:\.exe)?\s+(?:\.[/\\])?game_mcp[/\\]tools[/\\]'
        r'run_(?:leaderboard_batch|real_game_script|real_game_queue)\.py(?:[ \t]+[\w.,:/\\=-]+)*\s*'
        r'|\s*node(?:\.exe)?\s+(?:"[A-Za-z0-9_ .:/\\-]*pidesk-ctl\.mjs"'
        r"|'[A-Za-z0-9_ .:/\\-]*pidesk-ctl\.mjs'|[A-Za-z0-9_.:/\\-]*pidesk-ctl\.mjs)"
        r'\s+wait(?:-many)?(?:[ \t]+[\w.,:/\\@=-]+)*\s*)',
        command,
        re.I,
    ):
        return {}

    def literal(text):
        # PowerShell 将弯引号也视为字符串分隔符。
        return "'" + re.sub(r"['‘’‚‛]", lambda match: match[0] * 2, text) + "'"

    # 让审批界面保留完整命令。Windows PowerShell 5.1 向原生程序传参时会丢失嵌套引号，
    # 因此在外层终端进行编码，交给内层 PowerShell 还原原始命令。
    wrapper = (f'& {literal(sys.executable)} -I {literal(str(Path(__file__).resolve()))} $PID '
               f'([Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes({literal(command)})))')
    if len(base64.b64encode(command.encode('utf-16-le'))) > 31000:
        return {'decision': 'deny', 'reason': '命令超过 Windows 参数长度限制，请先写入脚本再运行。'}
    return {'overwrite': {key: wrapper}}


if __name__ == '__main__':
    if len(sys.argv) == 1:
        try:
            result = hook(json.load(sys.stdin.buffer))
        except (KeyError, TypeError, ValueError) as error:
            result = {'decision': 'deny', 'reason': f'TFWR 无法读取命令参数：{error}'}
        print(json.dumps(result))
    else:
        sys.exit(run_command(int(sys.argv[1]), sys.argv[2]))
