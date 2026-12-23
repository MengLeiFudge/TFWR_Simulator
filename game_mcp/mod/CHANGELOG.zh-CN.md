# 更新记录

[English](CHANGELOG.md) | 简体中文

## 0.3.2 — 2026-12-24

- 新增 `General.AutoImportNewScripts`（默认 `true`）：启动时与运行中空闲期自动发现直接复制到当前存档目录的新增 `.py` 文件，在不改动已有窗口布局的前提下于初始位置按序叠放并默认折叠。
- 优化 `arrange` 控制命令：只按序叠放并一键折叠显式指定的脚本窗口，不再改动工作区内的其余窗口布局。
- 增强排行榜 `item_snapshot` 进度快照：补充基于真实墙钟的预计剩余时间（`leaderboard_eta_real_seconds`）。

## 0.3.1 — 2026-11-18

- 新增实时字段 `saving`（取原版 `Saver.IsSaving`），与请求终态无关；保存超时或取消后仍反映后台写盘，客户端据此阻止覆盖存档脚本，避免旧快照把旧代码写回。
- 修复即时 `stop` 与旧请求收口相撞：活动请求已被更新请求接替时不再写旧终态，避免 `stop --replace` 的完成状态被覆盖成 `failed`。
- 运行不再有时间语义：`run` 不要求 `timeout_seconds`，模组启动后一直观察到脚本自然结束；新增 `Advanced.MaxRunSeconds`（默认 0，范围 0～86400），是每次 run 都生效的现实秒上限，不检测客户端是否存活，被它掐掉记 `failed`（`run exceeded MaxRunSeconds=<n>s`），不算完成。
- `Advanced.ScriptReadyTimeoutSeconds` 默认改为 0 并明确表示不限时（与 `SaveTimeoutSeconds` 一致），不再是“0 即立即失败”；工作区已就绪但目标窗口不存在时立即判失败，不再等上限。
- 重复或落后的 `request_id` 不再静默丢弃：写 `failed` 并在 `last_error` 说明已处理到哪个编号。
- 取消请求字段 `timeout_seconds`；`protocol_version` 改为只由模组发布（升到 4），客户端声明不再参与判定，已知命令按名字执行、未知命令写 `failed`。
- 终态 `done`/`failed`/`superseded` 不是活动请求，新请求可直接覆盖，客户端不必先写 `idle`。

## 0.3.0 — 2026-11-17

- 新增控制命令：`save`、`play`、`stop`、`ok`、`open`、`close`、`minimize`、`unminimize`、`dock`、`arrange`、`list`，协议版本升到 3。
- 新增实时字段 `executing`、`leaderboard_running`、`leaderboard_screen`、`busy_windows` 及 `General.AutoOkLeaderboardResult`。
- 保存统一走异步 `Saver.Save`，由 `Advanced.SaveTimeoutSeconds` 控制保存时限。

## 0.2.4 — 2026-11-17

- 补上打包清单中的 `CHANGELOG.md`；插件 DLL 与 `0.2.3` 一致。

## 0.2.3 — 2026-11-17

- 适配游戏更新后的 `Saver.Save(MainSim)` 异步 `Task<bool>` 签名，`quit` 逐帧等待保存完成。

## 0.2.2 — 2026-10-24

- 新增 `prepare` 后台准备工作区和 `quit` 保存退出接口（协议版本 2）。

## 0.2.1 — 2026-10-24

- 修复停止后再次执行时的输出文件占用，补充 Steam 初始化与榜单下载诊断。
