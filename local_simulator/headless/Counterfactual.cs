using System.Globalization;

public sealed class Counterfactual
{
    internal sealed record Site(string Module, int First, int Last)
    {
        public bool Matches(ProgramState state)
        {
            var source = state.CurrentExecutingNode?.boxedParams;
            var window = source?.codeWindow;
            if (window == null || !string.Equals(window.fileName, Module, StringComparison.OrdinalIgnoreCase)) return false;
            int line = window.LineAt(source!.wordStart);
            return line >= First && line <= Last;
        }

        public static Site Parse(string module, string lines)
        {
            string[] span = lines.Split('-');
            if (string.IsNullOrWhiteSpace(module) || Path.GetFileName(module) != module ||
                span.Length is < 1 or > 2 || !int.TryParse(span[0], out int first) ||
                !int.TryParse(span[^1], out int last) || first < 1 || last < first)
                throw new ArgumentException($"Expected module.py:line or module.py:first-last: {module}:{lines}");
            return new Site(Path.GetFileNameWithoutExtension(module), first, last);
        }
    }

    internal sealed record Rule(string Spec, SideEffect Action, Site? Site, double Factor);

    private static readonly Dictionary<string, SideEffect> Actions = new(StringComparer.Ordinal)
    {
        ["move"] = SideEffect.Move, ["swap"] = SideEffect.Swap, ["plant"] = SideEffect.Plant,
        ["harvest"] = SideEffect.Harvest, ["till"] = SideEffect.Till, ["use_item"] = SideEffect.UseItem,
        ["unlock"] = SideEffect.Unlock, ["spawn_drone"] = SideEffect.SpawnDrone
    };

    internal static Rule ParseAction(string spec)
    {
        string[] pair = spec.Split('=');
        string[] target = pair[0].Split(':');
        if (pair.Length != 2 || target.Length is not (1 or 3) || !Actions.TryGetValue(target[0], out var action) ||
            !double.TryParse(pair[1], NumberStyles.Float, CultureInfo.InvariantCulture, out double factor) ||
            !double.IsFinite(factor) || factor < 0)
            throw new ArgumentException($"Expected action[:module.py:line[-line]]=factor (nonnegative): {spec}");
        return new Rule(spec, action, target.Length == 1 ? null : Site.Parse(target[1], target[2]), factor);
    }

    internal static Site ParsePoll(string spec)
    {
        string[] target = spec.Split(':');
        if (target.Length != 2 || target[1].Contains('-')) throw new ArgumentException($"Expected module.py:line: {spec}");
        return Site.Parse(target[0], target[1]);
    }

    internal static double ParseVmScale(string spec)
    {
        if (!double.TryParse(spec, NumberStyles.Float, CultureInfo.InvariantCulture, out double factor) ||
            !double.IsFinite(factor) || factor < 0.01 || factor > 10.0)
            throw new ArgumentException($"Expected --vm-scale factor in [0.01, 10.0] (strictly positive to avoid zero-tick busy-wait hangs): {spec}");
        return factor;
    }

    private readonly Dictionary<SideEffect, Rule[]> actionRules;
    private readonly (string Spec, Site Site)[] pollRules;
    public double? VmScale { get; }
    private readonly string? vmScaleKey;
    private readonly Dictionary<ProgramState, double> vmResiduals = new(ReferenceEqualityComparer.Instance);
    public Dictionary<string, long> Hits { get; }

    internal Counterfactual(IEnumerable<Rule> actions, IEnumerable<(string Spec, Site Site)> polls, double? vmScale = null, string? vmScaleSpec = null)
    {
        // Later rules take precedence so a specific site can override a broad rule.
        actionRules = actions.Reverse().GroupBy(rule => rule.Action).ToDictionary(group => group.Key, group => group.ToArray());
        pollRules = polls.ToArray();
        VmScale = vmScale;
        vmScaleKey = vmScale.HasValue ? $"vm_scale:{vmScaleSpec ?? vmScale.Value.ToString(CultureInfo.InvariantCulture)}" : null;
        Hits = actions.Select(rule => $"act_cost:{rule.Spec}").Concat(pollRules.Select(rule => $"poll_ripe:{rule.Spec}"))
            .ToDictionary(rule => rule, _ => 0L);
        if (vmScaleKey != null) Hits[vmScaleKey] = 0L;
    }

    public double ScaleVm(ProgramState state, double ticks)
    {
        if (!VmScale.HasValue || ticks <= 0) return ticks;
        if (vmScaleKey != null) Hits[vmScaleKey]++;
        // Bresenham 整数残差累加器：严格保持 OpCount 为整数，避免调度器 Math.Floor(GlobalOpCount + dt) 小数死锁。
        double acc = vmResiduals.GetValueOrDefault(state) + ticks * VmScale.Value;
        double whole = Math.Floor(acc + 1e-12);
        vmResiduals[state] = Math.Max(0.0, acc - whole);
        return whole;
    }

    public double Charge(SideEffect action, ProgramState state, double ticks)
    {
        if (ticks <= 0 || !actionRules.TryGetValue(action, out var rules) ||
            action != SideEffect.SpawnDrone && state.ReturnValue is PyBool { num: 0 }) return ticks;
        foreach (Rule rule in rules)
        {
            if (rule.Site != null && !rule.Site.Matches(state)) continue;
            Hits[$"act_cost:{rule.Spec}"]++;
            if (rule.Factor == 1) return ticks;
            double scaled = ticks * rule.Factor;
            if (scaled >= int.MaxValue) throw new ArgumentException($"Scaled action exceeds the tick range: {rule.Spec}");
            return Math.Max(1, Math.Round(scaled, MidpointRounding.AwayFromZero));
        }
        return ticks;
    }

    public void Ripen(ProgramState state, Drone drone)
    {
        if (pollRules.Length == 0 || drone.EntityUnderDrone() is not Growable { Harvestable: false } crop) return;
        foreach (var rule in pollRules)
        {
            if (!rule.Site.Matches(state)) continue;
            crop.Instagrow();
            Hits[$"poll_ripe:{rule.Spec}"]++;
            return;
        }
    }
}
