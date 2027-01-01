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

## 低费用移动与多点路线

[原版导出器](export_m_cache_next_gen.py) 来自用户提供的 `m_cache_31Dec_2.zip`，SHA256 为 `31160eb57ce430b1b04eae702d66b93d26302f21c4b36763472b60d0752e45c0`。本地生成无需下载或解压。外部源码许可尚未确认，仅供本地使用。

- [movement.py](movement.py) 的 `move_block(n)` 和 `distance_block(n)` 生成固定边长的移动与距离表。坐标打包为 `x * (2*n+1) + y`，用目标减当前位置查表。已知起点时直接传入，成功后复用返回位置。石英单机使用 `move_block(8, checked=True)`，遇阻立即返回假，成功返回真。
- 已有专用移动函数的榜用 `route_functions(8, prefix)` 生成函数索引，搭配 `positions(8)`。蘑菇单机编号从 1 起，需要在坐标表前补 0。不同尺寸、障碍或移动副作用会改变可行路线。
- `visit_order(27, stops)` 固定入口，对至多 16 个独立目标用原包的 `best_order` 精确排序，等长保留输入次序。金字塔扫描按接力分区分别求解，结果与原顺序等长。不可重排有先后依赖的推移、采收或派机。

### 2027-01-01 接入结果

下表使用正常解释器费用的 Rust 整轮配对。四榜在种子 1–8 和独立 2101–2120 均全胜，C# 种子 1 均达到目标。各榜版本和配对区间见对应研究页。

| 榜 | 接入点 | 独立 20 轮均值（秒） | 平均节省（秒） |
| --- | --- | ---: | ---: |
| [金字塔多机](lb_pyramids/README.zh-CN.md) | 三段接力后接入移动与距离表 | 210.691 → 209.579 | 1.112 |
| [炸药单机](lb_dynamite_single/README.zh-CN.md) | 安全格评分与移动共用位移 | 146.713 → 146.506 | 0.207 |
| [蘑菇单机](lb_mushrooms_single/README.zh-CN.md) | 远端搜索与移动共用函数表 | 246.096 → 245.955 | 0.141 |
| [石英单机](lb_ores_single/README.zh-CN.md) | 逐步检查移动结果 | 297.129 → 297.087 | 0.042 |

金字塔另用 3101–3124 同时测三个版本。v23 原版 214.129 秒，v24 分区接力 213.259 秒，v25 加移动和距离表 212.171 秒，累计省 1.959 秒。扫描点排序不变，未额外计收益。干草多机固定起终点，分窗口重排中间的灌木点，未减少总步数。

| 保留原版的榜 | 判据 |
| --- | --- |
| 竹子单机、多机 | 分轴表在 1–8 较快，2101–2120 分别慢 0.146、0.165 秒。 |
| 炸药、石英、南瓜、向日葵多机 | 完整表和分轴表均未通过 1–2。两版中较快的仍分别慢 0.498、0.116、0.590、0.290 秒。 |
| 向日葵单机、快速重置、地下快速重置 | 换开场表、4 边收菜表后 1–2 分别慢 1.966、6.045、0.666 秒。地下重置另测 12 边移动，慢 0.457 秒。快筛只否决该实现。 |
| 恐龙、迷宫单双机 | 蛇身、墙和通行反馈决定下一步，空场最短路不能直接替换。 |
| 金字塔单机、蘑菇多机、南瓜单机、藏宝图 | 已用专用路线函数、按位置索引的距离表或按探测状态展开的动作。 |
| 干草、木头、胡萝卜、仙人掌、稻米单双机 | 保留固定作业顺序、播收时序或已有展开步序。除上述干草试验，未对这些榜重写作业调度。 |

## 区域与多机调度

[dispatch.py](dispatch.py) 在生成脚本时计算路径和派机顺序，游戏内不需要导入它。`walk` 只处理无障碍两点间的移动，默认允许跨边。`wrap=False` 关闭跨边，蛇身、迷宫墙和其他动态障碍仍需单独处理。

| 任务 | 用法与限制 |
| --- | --- |
| 等面积环面分区 | `tiles(32, 4, 8, (2, 4))` 返回 32 条蛇形路线，允许区域跨边。宽、高分别整除边长。 |
| 不等工作量 | `split_route(costs, ready)` 按给定机序切连续非空段，最小化最晚完工时间。每项费用固定，每机就绪时间不随切点改变。可将连续路径上的不规则区域按此切分。 |
| 末端接力 | `relay(lanes)` 让先到的扫描机接手后续平行带的末列。输入按外到内排序，同向且末列对齐。转场用 `walk`，沿途经过的格子不自动执行任务。见[金字塔生成器](lb_pyramids/pyramids_gen.py)。 |
| 同点派机 | `broadcast(work, spawn)` 返回根任务、每机按序派出的子任务和预计完成时间。父子同时支付一次派机费，所有机器从同一点出发，派完再作业。只在工作量固定且无等待、无依赖时保证最短工期。 |

在仓库根目录执行 `python -B leaderboard/research/test_dispatch.py` 检查环绕、覆盖、切分和派生顺序。`python -B leaderboard/research/dispatch_trials.py` 将向日葵、干草的对照候选写入 `.codex/tests/dispatch/`，不会替换正式版。向日葵 v18 改用偏移分区和非均衡派机后，Rust 1–8 均省 0.286 秒，但 1701–1724 均慢 0.068 秒。干草 v12 只按移动和种灌木成本派机，1–2 均慢 0.079 秒。两者均保留原版。实际收益须计入生长、共享物资与同步等待。
