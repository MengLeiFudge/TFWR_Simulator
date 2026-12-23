# 游戏解释器计费与节时写法

[English](interpreter_cost_notes.md) | 简体中文

写策略时按本页选择等价且更便宜的写法。先保证动作、收益和状态正确，再计算初始化、循环主体与恢复成本。**0t只描述指定操作，不代表整段算法免费。**

## 依据与验证范围

社区来源：[How to Commit Ticks Fraud: Tricks for Saving Ticks](https://discord.com/channels/988081966035402783/1513765931900469348)。2026-10-26通过已登录的Discord桌面界面阅读主帖、已加载讨论、`cactus_ztc.py`和`walker_zero.py`附件。附件未执行或部署。社区说法必须对照当前游戏实现，不能直接作为模型参数。

2026-10-27核对当时安装文件：Core.dll SHA256 `b8ac8d22b614d9e48d3affa9a4de9c77e799b824ed8f50dc2e494cc2dd9f9082`；Utils.dll SHA256 `e2bec8c874a94bd24c5c73e1f967c1f30b2c90912dc83474b77cbf7c6448f9b3`。本页费用来自Core的`UnaryExprNode`、`CallNode`、`BinaryExprNode`、`ImportNode`、`StringConstructor`和Utils的`PyString.Size/Contains`、`CodeUtilities.ToNiceString`。

同源脚本在实机request140与本地模型产生139条完全一致的输出，包含返回值和逐段累计tick，最后检查点为1008t。另有32条历史实机输出回归一致，17个正式策略通过编译转换。范围见[模拟验收](../local_simulator/headless/validation.md)。这组证据验证下列具体写法；不替代完整策略的实机计时。

## 常用操作费用

| 操作 | 当前规则 | 写法选择与边界 |
| --- | --- | --- |
| 普通变量读取、赋值、解包 | 0t（元组）；**1t（列表解包）** | `AssignmentNode.Assign`（`Language.cs:152`）对 `PyList` 解包另收 1t，解包已有 `PyTuple` 0t；新建元组收 1t，`ListNode`（`Language.cs:1827`）建表收 `max(1, len(list))`t，只读常量表一律用元组 |
| `if a and b` / `if a or b` vs 嵌套 `if` | `and`/`or` 严格短路但算子本身仍收 1t | `BinaryExprNode`（`Language.cs:357–376`）见假/见真直接短路；热循环内 `if a: if b:` 假时 1t、真时 2t，比 `if a and b:`（假 2t / 真 2t）每次短路净省 1t；`if a: ... elif b: ...` 同理 |
| `pass` vs `continue` / `_ = None` / `return` | `pass` 1t；`continue`、`_ = None`、单值或空 `return` 均为 **0t** | `Language.cs:2088`（`PassNode` 收费 `operationOps`）与 `Language.cs:1179`（`ContinueNode` 传 `0.0`）；等待循环 `while not can_harvest(): continue` 轮询精度 1t，优于 `pass`（2t）；多值 `return a, b` 因构造元组收 1t |
| `for _ in range(n - 1):` vs `range(n, 1, -1)` | 省去 `n - 1` 的 1t 减法 | 不关心循环索引值时，3 参 `range(n, 1, -1)` 与 `range(n - 1)` 迭代次数相同且少一次减法 |
| 默认参数求值时机 | **每次缺省调用现算**（非定义时算一次） | `FunctionNode.Execute`（`Language.cs:1509–1515`）在每次省略实参时求值默认槽；可写 `cx=get_pos_x()` 省分支，但避免把昂贵计算或容器构造放默认参数 |
| 函数内 `global f; def f():` 热切换 | 保留静态 **0t** 分派（切换定义时付 1t） | `Language.cs:2510` 函数顶层块 `isStatic=true`，而 `if`/`for`/`while` 块内 `def` 为 `isStatic=false`（调用 +1t）；用辅助函数重定义 `global f` 可消除高频 `if first:` 判断，或用 `def f(): return` 做真 0t 禁用（注意 `f = get_tick_count` 会失静态标记、`CallNode` `Language.cs:916` 实收 1t） |
| 试做判返回值（如 `while not plant(Rice): dig()`） | 每次失败 `plant()` 1t + `not` 0t | 替代 `while get_ground_type() != Clay: dig(); plant(Rice)`（每格多 `get_ground_type` 1t + `!=` 1t + 末次判断），每格稳省 `k + 2` ticks；触发的 `warning_cant_plant_on_ground` 属无害提示，不阻断验收。同类还有 `move(d)` / `push(d)` 省 `can_move` / `can_push` |
| 一元`not`、正负号 | 运算本身0t | 操作数求值另计；仅在语义等价时用`not count`代替`count == 0` |
| `if not count` / `if count == 0` | 对普通数值分别1t / 2t | 1t来自分支；`None`、空容器等不能一律按数值零处理 |
| 函数定义 | 每次执行定义1t | 生成很多静态函数仍有初始化费用 |
| 模块级大表构造 | 逐节点串行计费，全部落在开局 | 32行×约95个数字的`DATA`表实测1.18游戏秒；改成每架一个函数按需返回本机那一行，各机并行构造约0.03秒，开局省1.1秒（`lb_cactus` 2026-11-19） |
| 直接静态自定义函数调用 | 分派0t | 函数体、参数求值、默认参数求值另计 |
| 动作的货币换算 | `move`200t；实测1t≈0.00016游戏秒（`x = x + 1`空循环1000次0.16秒），故一次`move`≈0.0329秒 | 按动作数估时代入此换算；一次带元组成员判断约4~5t（1000次0.86秒），可用来判断把字典查询换成展开标量是否值得 |
| `swap` | 源码当前口径：成功 **200t**、失败 1t（`Core.decompiled.cs:15629–15634` 直接按 `actionOps` / `operationOps` 计费） | 排序类脚本按每次成功交换与一次 `move` 同等 `200t` 折算 |
| 工厂返回静态函数后立即调用 | 返回表达式保留静态标记，分派0t | `factory()()`仅在返回值仍静态时成立；工厂本体、内部定义与参数另计，先赋给变量会失去该名称的静态标记 |
| 自定义函数别名、重新赋值、条件定义后调用 | 分派1t | `f = f`也会失去该名称的静态标记 |
| 内置函数经变量或绑参调用 | 不额外收取自定义函数的分派费 | API自身费用不变，例如成功`move`仍为200t |
| 模块属性访问`hi.r`（静态模块名） | 0t | 顶层`import hi`得到静态名；`hi.r = x`写入的属性本身是动态的，之后经它取自定义函数调用分派1t |
| 模块别名访问`hi_alias = hi`后`hi_alias.r` | 1t | 别名是普通变量，属性访问按左侧动态计费；直接用静态模块名访问即可省掉这1t |
| `from helper import *` | 导入后本作用域每个内置调用+1t | 模块元素表包含模块作用域注册的全部内置函数，导入时把已存在的静态内置名降级为动态；`import helper`和`from helper import f`不受影响 |
| `get_tick_count()`、`get_time()`、`quick_print()` | 名字为静态时0t，动态时每次1t | 输出参数中的运算照常计费；`print()`约1游戏秒；名字是否静态取决于导入方式，见下方通配导入 |
| `str(value)` | 转换本身1t | 没有统一的“字符串操作每8字符收费”规则 |
| 游戏枚举/常量作字典或集合键 | 每个常量大小为1 | `Items.Weird_Substance`等常量不按显示名称长度收费；元组键再累加各元素大小 |
| 字符串作字典/集合键 | `max(1, L // 8)` | `L`为UTF-16代码单元数；元组键递归累加各元素大小 |
| 字符串包含`part in text` | `len(text)` | 按全串长度计费，包括提前命中；支持子串，空串成本0t |
| 字符串`left + right` | `max(1, len(left) + len(right))` | `+=`按结果长度收费，空串加空串为0t |
| 字符串索引 / 切片 | 1t / `max(1, 结果长度)` | 长度与索引按UTF-16单元 |

### 字符串键：先算是否复用

当前源码中，键大小使用整数除法向下取整：长度9、15、16、24分别计1、1、2、3t。游戏`str((12, 31))`产生`"(12,31)"`，中间没有空格，长度7。已有两元素数值元组的字典查表为2t；预先转换并复用字符串键时，后续每次查表才降至1t。

## 函数绑参与启停

游戏的`value.function`把`value`绑定为该函数的第一个参数；普通值右侧的函数按词法名称查找，不是Python对象方法反射。再次绑定会替换旧首参。下面的内置调用没有额外动态分派费：

```python
north = North.move
north()                    # 正常移动并支付200t
north = get_tick_count
north()                    # 动态名调用免费内置仍收1t（CallNode: func.isFree && !isStatic）；真0t禁用须用静态重定义 def f(): return
north = North.move
```

自定义函数有不同的绑定费用：`value.f()`在`f`静态时分派0t；先`bound = value.f`再`bound()`，别名调用分派1t。通配导入`from helper import *`会把模块作用域注册的全部内置名降级为动态，令此后本作用域每个内置调用多收1t；优先用`import helper`或显式`from helper import f`。

## 固定槽位与引用状态

固定容量队列可以把运行时列表索引和移动换成普通变量赋值（游戏每条`global`只接受一个名称，不能写`global q0, q1, q2`）：

```python
q0 = 3
q1 = 2
q2 = 1

def pop_oldest():
    global q0
    global q1
    global q2
    result = q2
    q2 = q1
    q1 = q0
    q0 = None
    return result
```

## 母版与固定代码生成

日常直接采用已验证且清晰的便宜写法；复杂、重复的展开由固定工具生成少量变体，按实际总收益择优，生成的游戏脚本保持低于 100,000 AST 节点。

| 内容 | 存放位置 | 维护方式 |
| --- | --- | --- |
| 排行榜可读母版 | `leaderboard/research/lb_xxx/lb_xxx.py` | 人工修改策略、标记及必要注释 |
| 正式转换器 | `leaderboard/research/` | 人工维护受限转换规则；宿主工具，不部署到游戏 |
| 当前生成配方 | `leaderboard/research/lb_xxx/` 下同名 `*.codegen.json` | 保存选中规则、参数、生成命令及产物指纹 |
| 当前最好可执行版 | `leaderboard/scripts/lb_xxx.py` | 接入生成后只由工具重建，不手改 |
| 临时变体与原始回执 | `.codex/<研究主题>/` | 不进入正式脚本目录 |
| 旧正式版与淘汰归档 | `leaderboard/research/<lb_xxx>/history/` | 沿用 `history_manifest.json` 映射 |

## 合规与复核

只使用游戏预期机制，不利用 200 tick 结算窗口重复领取同一迷宫宝藏，不依赖模块缓存 bug 或无人机副本纠缠等异常获益。
