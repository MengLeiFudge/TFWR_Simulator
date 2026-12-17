using BepInEx.Configuration;

namespace TFWROracleRunner;

internal sealed class OracleRunnerConfig
{
    public OracleRunnerConfig(ConfigFile config)
    {
        Enabled = config.Bind(
            "General",
            "Enabled",
            true,
            "是否启用自动权威执行器。");
        TargetScriptName = config.Bind(
            "Advanced",
            "DefaultTargetScript",
            "lb_start",
            "请求没有给 target_script 时使用的窗口名，不带 .py。");
        AutoPlayMainMenu = config.Bind(
            "General",
            "AutoPlayMainMenu",
            false,
            "是否在没有外部请求时自动进入游戏。外部请求会自行进入工作区，不受此项限制。");
        StartupPollIntervalMs = config.Bind(
            "Advanced",
            "StartupPollIntervalMs",
            250,
            "轮询主菜单、工作区和 state.json 的时间间隔（毫秒），一般不用改。");
        ScriptReadyTimeoutSeconds = config.Bind(
            "Advanced",
            "ScriptReadyTimeoutSeconds",
            0f,
            new ConfigDescription(
                "等待工作区、空闲执行器或停止生效的现实秒上限（0至3600）；0表示不限时，请求保持requested等待。",
                new AcceptableValueRange<float>(0f, 3600f)));
        MaxRunSeconds = config.Bind(
            "Advanced",
            "MaxRunSeconds",
            0f,
            new ConfigDescription(
                "每次run无条件生效的现实秒上限（0至86400）；0表示不限时。按运行时长判断，不检测客户端是否存活，不参与成绩语义。",
                new AcceptableValueRange<float>(0f, 86400f)));
        SaveTimeoutSeconds = config.Bind(
            "Advanced",
            "SaveTimeoutSeconds",
            10f,
            new ConfigDescription(
                "等待游戏保存的时间上限（秒，0至60）；0表示不限时。",
                new AcceptableValueRange<float>(0f, 60f)));
        AutoOkLeaderboardResult = config.Bind(
            "General",
            "AutoOkLeaderboardResult",
            false,
            "排行榜结果页一出现就按 OK。外部队列等待运行结束时，结果页会继续让游戏报告 executing=true。");
        RequestStopGracePeriodSeconds = config.Bind(
            "Advanced",
            "RequestStopGracePeriodSeconds",
            3f,
            "停止后等待 StopMainExecution() 生效的观察窗口（秒），一般不用改。");
        AutoImportNewScripts = config.Bind(
            "General",
            "AutoImportNewScripts",
            true,
            "自动发现直接复制到当前存档目录的新增 .py 文件（启动时与运行中空闲期均生效），在不改动已有窗口布局的前提下于初始位置按序叠放并默认折叠。");
    }

    public ConfigEntry<bool> Enabled { get; }

    public ConfigEntry<string> TargetScriptName { get; }

    public ConfigEntry<bool> AutoPlayMainMenu { get; }

    public ConfigEntry<int> StartupPollIntervalMs { get; }

    public ConfigEntry<float> ScriptReadyTimeoutSeconds { get; }

    public ConfigEntry<float> MaxRunSeconds { get; }

    public ConfigEntry<float> SaveTimeoutSeconds { get; }

    public ConfigEntry<float> RequestStopGracePeriodSeconds { get; }

    public ConfigEntry<bool> AutoOkLeaderboardResult { get; }

    public ConfigEntry<bool> AutoImportNewScripts { get; }
}
