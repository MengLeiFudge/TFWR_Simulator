# 固定脚本生成器

`generate.py` 从带标记的母版或独立策略生成器产出可部署脚本。用模拟器对照选定配方后，再将产物纳入正式入口。流程与文件职责见[解释器费用说明](../interpreter_cost_notes.md#母版与固定代码生成)。

从仓库根目录生成并核对：

```bash
python3 leaderboard/research/generate.py leaderboard/research/lb_sunflowers_single/lb_sunflowers_single.codegen.json
python3 leaderboard/research/generate.py leaderboard/research/lb_sunflowers_single/lb_sunflowers_single.codegen.json --check
```

标记转换配方保存 `template`、`output` 和 `transforms`。独立生成配方保存 `generator`、`output` 和 JSON 对象 `params`，可同时指定 `template`。生成器与配方同放在对应的 `leaderboard/research/<lb_xxx>/`，提供 `generate(params, template)` 并返回游戏脚本文本。参数使用 JSON 原生类型。可选母版作为 UTF-8 文本传入，省略时传入 `None`。

生成器返回的前两行是 `from __builtins__ import *` 和 `# 完整轮时间：…`。工具补上来源、配方和修改入口三行。`--check` 只读，逐字节重建产物并核对 `command`、产物以及适用输入的 SHA256。独立模式分别记录 `generator_sha256`、`driver_sha256` 和规范化 JSON 的 `params_sha256`。标记模式的 `generator_sha256` 仍指 `generate.py`。修改 `generate.py` 后核对全部配方。`.gitattributes` 固定生成链使用 LF。

适合离线编译的内容有四类。

1. 静态路径、闭环步序、环绕与物理接缝。
2. 有限域标量槽和逐格分派。生成后用原版解析器检查，并把源码节点控制在榜单 100,000 上限内。
3. 多机按需或分机建表。只为实际工作的区域支付初始化费用。
4. 从整轮批数、目标和单位副作用推导出的累计配额。

支持的转换：

| 配方项 | 母版标记 | 转换与限制 |
| --- | --- | --- |
| `unroll: true` | 固定`for`前一行的`#@unroll` | 只展开普通变量遍历整数常量`range`，1～64次；逐次写回循环变量。拒绝本层`break`／`continue`、循环`else`、内部函数／类定义、重绑定`range`及重叠标记；内层循环自己的退出可保留 |
| `wrap_paths: {"size": 8, "stride": 16}` | `#@wrap_paths 8 16`，下一行为`SUN_DISTANCE, SUN_PATHS = sunflower_tables()` | 预生成相对坐标的距离和方向表，替换运行时初始化；母版保留可直接执行的等价建表函数 |
| `unroll: false`或省略转换 | 可保留标记 | 保持策略源码，只添加溯源头；用于展开未改善整轮时间的配方 |

这是受限的源码转换，CPython AST只用于定位转换范围。母版和产物均须经过模拟器的原版游戏Tokenizer／Parser，以及相同初始场景、目标、seed和预算的效率对照。预生成减少初始化时间后，成熟、补水、随机调用和无人机调度仍可能改变，不能把省下的解释器tick直接相加当整轮收益。

当前接入：

- [向日葵单机母版](lb_sunflowers_single/lb_sunflowers_single.py)与[配方](lb_sunflowers_single/lb_sunflowers_single.codegen.json)：预生成8格环绕表。原版10k Power完整目标，seed0/1/123，母版280.691307／273.444023／272.665250秒，生成版274.942145／271.259655／270.254543秒；每例15墙钟秒。整轮收益包含时间变化后的实际成熟与生产，不声称三例动作序列完全一致。更早动态距离表示的源码费用与完整对照见[单榜记录](lb_sunflowers_single/README.md)。
- [稻米多机母版](lb_rice/lb_rice.py)与[配方](lb_rice/lb_rice.codegen.json)：保留三个固定循环标记，选中`unroll: false`。2M Rice完整目标三seed均值111.758228秒；相同母版展开为112.073841秒，两个seed退步。结果与重建规则见[多机](lb_rice/README.md)。
- [稻米单机生成器](lb_rice_single/rice_single_gen.py)与[配方](lb_rice_single/lb_rice_single.codegen.json)：生成 `Torus-20` 环面零跨越错层双环（`A20 + B44`）、每带 `clear()` 保留水位与末带 20 格复用。24-seed 配对均值 148.602s → 137.567s（-11.035s），游戏随机 60 轮均值 137.513s，100-seed 零掉产压测全过。见[单机](lb_rice_single/README.md)。
- [南瓜单机生成器](lb_pumpkins_single/pumpkin_single_gen.py)与[配方](lb_pumpkins_single/lb_pumpkins_single.codegen.json)生成 8×8 相对螺旋、64 个成熟槽、两步回访派发与 52 波累计感染配额。冻结对照、验收及回退策略见[单榜记录](lb_pumpkins_single/README.md)。
- [南瓜多机生成器](lb_pumpkins/pumpkin_multi_gen.py)与[配方](lb_pumpkins/lb_pumpkins.codegen.json)先检查跨区满 2×2，再按块尺寸生成闭环、四格种植函数和修补短跳表。机主用路径索引从收割落点续播。[配对与随机验收](lb_pumpkins/README.md)
