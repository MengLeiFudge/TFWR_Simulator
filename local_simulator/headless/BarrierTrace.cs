using System.Runtime.CompilerServices;
using System.Text.Json;

public sealed class BarrierTrace : IDisposable
{
    private sealed record Role(int Drone, int Generation);
    private sealed record Position(int X, int Y, int Depth);
    private sealed record Start(string Name, string? Module, int? Line, long Ns, Role Drone, Position? Position, Role? Target);
    private static readonly HashSet<string> Tracked = ["harvest", "plant", "swap", "use_item", "spawn_drone", "wait_for", "move", "till"];
    private static readonly JsonSerializerOptions Json = new() { PropertyNamingPolicy = JsonNamingPolicy.SnakeCaseLower };
    private readonly StreamWriter output;
    private readonly Dictionary<ProgramState, Start> active = new();
    private readonly ConditionalWeakTable<ProgramState, Role> roles = new();
    private readonly ConditionalWeakTable<PyDroneHandle, Role> handles = new();
    private readonly Dictionary<int, int> generations = new();
    private double[]? preHarvest;
    private int wave = 1;

    public BarrierTrace(string path, int seed, string script)
    {
        output = new StreamWriter(path, false, new System.Text.UTF8Encoding(false));
        Write(new { kind = "round", version = 1, seed, script });
    }

    public void Begin(ProgramState state, string name, List<IPyObject> args, Simulation sim)
    {
        if (!Tracked.Contains(name)) return;
        var node = state.CurrentExecutingNode?.boxedParams;
        var window = node?.codeWindow;
        Role? target = name == "wait_for" && args.Count > 0 && args[0] is PyDroneHandle handle && handles.TryGetValue(handle, out var role)
            ? role : null;
        active[state] = new Start(name, window?.SourcePath, window?.LineAt(node!.wordStart), sim.CurrentTime.nanoseconds,
            Identify(state), Locate(sim, state.DroneId), target);
    }

    public void BeforeHarvest(Simulation sim) => preHarvest = (double[])sim.farm.Items.items.Clone();

    public void Complete(ProgramState state, Simulation sim, double ticks, bool failed)
    {
        if (!active.Remove(state, out var start)) return;
        bool success = !failed && (start.Name switch
        {
            "spawn_drone" => state.ReturnValue is PyDroneHandle,
            "wait_for" or "till" => true,
            _ => state.ReturnValue is PyBool { num: not 0 }
        });
        Role? target = start.Target;
        if (success && start.Name == "spawn_drone" && state.ReturnValue is PyDroneHandle spawned)
        {
            target = Identify(sim.Execution.States[spawned.id]);
            handles.AddOrUpdate(spawned, target);
        }
        Dictionary<string, double>? gain = null;
        if (start.Name == "harvest" && preHarvest != null)
        {
            if (success)
            {
                gain = new();
                foreach (var item in ResourceManager.GetAllItems())
                {
                    double delta = sim.farm.Items.items[item.itemId] - preHarvest[item.itemId];
                    if (delta > 0) gain[item.itemName] = delta;
                }
            }
            preHarvest = null;
        }
        Write(new { kind = "api", wave, api = start.Name, drone = start.Drone.Drone, start.Drone.Generation,
            start.Module, start.Line, issued_ns = start.Ns, completed_ns = sim.CurrentTime.nanoseconds,
            from = start.Position, to = Locate(sim, state.DroneId), ticks, success, target, gain });
        if (success && start.Name == "harvest") wave++;
    }

    private Role Identify(ProgramState state) => roles.GetValue(state, key =>
    {
        int generation = generations.GetValueOrDefault(key.DroneId) + 1;
        generations[key.DroneId] = generation;
        return new Role(key.DroneId, generation);
    });

    private static Position? Locate(Simulation sim, int droneId) => sim.farm.drones[droneId] is { } drone
        ? new Position(drone.pos.x, drone.pos.y, drone.depth) : null;

    private void Write(object row) => output.WriteLine(JsonSerializer.Serialize(row, Json));
    public void Dispose() => output.Dispose();
}
