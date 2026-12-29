from __builtins__ import *
# 完整轮时间：11:09.406（2026-12-29 v11 SetNode 去重重掷 + dir_choose 顺逆优选 + 平坦表 solver，Rust 固定 8 种子配对 671.936→669.406s 8/8 全胜均省 -2.530s，较 v09 累计省 -4.517s，C# seed 1 679.098→675.820s 省 -3.278s，零错误）

Rock = Grounds.Rock
Sand = Grounds.Sand
Limestone = Grounds.Limestone
Sunflower = Entities.Sunflower
Power = Items.Power
E = East
W = West
N = North
S = South
RSET = {Rock}
Dirt = Grounds.Dirt
M1 = {Sand: 0, Dirt: 1, Limestone: 1, Rock: 1}
M2 = {Sand: 0, Dirt: 2, Limestone: 2, Rock: 2}
M8 = {Sand: 0, Dirt: 8, Limestone: 8, Rock: 8}
M32 = {Sand: 0, Dirt: 32, Limestone: 32, Rock: 32}
M128 = {Sand: 0, Dirt: 128, Limestone: 128, Rock: 128}
HA0 = (0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)
HA1 = (0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)
HA2 = (0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)
HA3 = (0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)
HA4 = (0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)
HA5 = (0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)
HA6 = (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)
HA7 = (0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)
HAS_ADJ = (HA0,HA1,HA2,HA3,HA4,HA5,HA6,HA7)
HAS_LEFT = (0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)
NOT_RIGHT = (0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)
NOT_TOP = (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)
B1 = (0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1)
B3 = (0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1)
B5 = (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)
B3_0 = (None,None,None,None,None,None,None,(0, 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0),None,None,None,(0, 1, 1, 3, 3, 1, 0, 0, 1, 3, 0, 1, 0),None,(0, 0, 0, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0),(1, 1, 1, 3, 3, 1, 1, 1, 1, 3, 1, 1, 1),None,None,None,None,(0, 1, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4),None,(0, 0, 0, 4, 4, 4, 0, 0, 0, 0, 0, 0, 0),(1, 1, 1, 4, 4, 4, 4, 1, 1, 4, 1, 1, 1),None,None,(0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),(1, 1, 1, 3, 3, 1, 1, 1, 1, 3, 1, 1, 1),None,(2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 2, 2, 2),None,None,None,None,None,None,(0, 1, 1, 5, 5, 5, 5, 5, 5, 5, 0, 5, 5),None,(0, 0, 2, 2, 2, 5, 0, 0, 0, 0, 0, 0, 0),(1, 1, 1, 5, 5, 5, 5, 5, 5, 5, 1, 5, 5),None,None,(0, 0, 0, 3, 3, 5, 0, 0, 0, 0, 0, 0, 0),(1, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 1),None,(2, 2, 2, 3, 3, 5, 5, 3, 3, 3, 2, 5, 5),None,None,None,None,(0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),(1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),None,(2, 2, 2, 2, 2, 5, 5, 2, 2, 2, 2, 2, 2),None,None,None,(3, 3, 3, 3, 3, 5, 5, 3, 3, 3, 3, 5, 5),None,None,None,None,None,None,None,None,None,None,(0, 1, 1, 1, 6, 6, 6, 6, 1, 6, 0, 1, 6),None,(0, 2, 2, 2, 2, 6, 6, 6, 2, 6, 2, 2, 6),(6, 1, 1, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6),None,None,(0, 0, 0, 3, 3, 6, 6, 0, 0, 0, 0, 0, 0),(1, 1, 1, 3, 3, 6, 6, 6, 1, 6, 1, 1, 6),None,(6, 6, 2, 3, 6, 6, 6, 6, 6, 6, 6, 6, 6),None,None,None,None,(0, 0, 0, 4, 4, 4, 0, 0, 0, 0, 0, 0, 0),(1, 1, 1, 4, 4, 4, 6, 6, 1, 6, 1, 1, 6),None,(2, 2, 2, 2, 2, 6, 6, 6, 2, 6, 2, 2, 6),None,None,None,(6, 3, 3, 3, 3, 6, 6, 6, 3, 6, 6, 6, 6),None,None,None,None,None,None,None,None,(0, 0, 0, 0, 5, 5, 0, 0, 0, 0, 0, 0, 0),(1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),None,(2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2),None,None,None,(3, 3, 3, 3, 3, 5, 5, 3, 3, 3, 3, 5, 5),None,None,None,None,None,None,None,(5, 5, 4, 4, 4, 5, 5, 5, 5, 5, 5, 5, 5),None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,(0, 1, 1, 1, 1, 1, 7, 7, 1, 7, 0, 1, 0),None,(0, 2, 2, 2, 2, 2, 7, 7, 2, 7, 2, 2, 0),(1, 1, 1, 1, 1, 1, 7, 7, 1, 7, 1, 1, 1),None,None,(0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0),(1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),None,(7, 7, 2, 3, 3, 7, 7, 7, 7, 7, 7, 7, 7),None,None,None,None,(0, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4),(1, 1, 1, 4, 4, 4, 4, 7, 1, 7, 1, 1, 1),None,(2, 2, 2, 2, 4, 4, 4, 7, 2, 7, 2, 2, 2),None,None,None,(7, 7, 3, 3, 3, 7, 7, 7, 7, 7, 7, 7, 7),None,None,None,None,None,None,None,None,(0, 0, 0, 5, 5, 5, 5, 7, 5, 7, 0, 5, 0),(7, 1, 1, 7, 5, 5, 7, 7, 7, 7, 7, 1, 7),None,(2, 2, 2, 2, 2, 5, 5, 7, 2, 7, 2, 2, 2),None,None,None,(5, 5, 3, 3, 5, 5, 5, 5, 5, 5, 5, 5, 5),None,None,None,None,None,None,None,(7, 5, 4, 4, 4, 5, 5, 7, 5, 7, 7, 5, 7),None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,(0, 0, 0, 7, 6, 6, 6, 7, 7, 7, 0, 0, 0),(1, 1, 1, 1, 1, 1, 6, 7, 1, 7, 1, 1, 1),None,(2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2),None,None,None,(3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3),None,None,None,None,None,None,None,(7, 4, 4, 4, 4, 4, 4, 7, 4, 7, 7, 4, 7),None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,(7, 5, 5, 5, 5, 5, 5, 7, 5, 7, 7, 5, 7),None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None)
B2_S3F = (None,None,None,(1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),None,(1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1),(1, 1, 0, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1),None,None,(1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1),(1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1),None,(1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),None,None,None,None,(1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1),(1, 1, 1, 0, 0, 0, 0, 1, 1, 0, 1, 1, 1),None,(1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1),None,None,None,(1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0, 0),None,None,None,None,None,None,None,None,(1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1),(1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1),None,(1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1),None,None,None,(1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0),None,None,None,None,None,None,None,(1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,(1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1),(1, 1, 1, 1, 0, 0, 0, 0, 1, 0, 1, 1, 0),None,(1, 1, 1, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0),None,None,None,(0, 1, 1, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0),None,None,None,None,None,None,None,(0, 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0),None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,(0, 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0),None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,(1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),(1, 1, 1, 1, 1, 1, 0, 0, 1, 0, 1, 1, 1),None,(1, 1, 1, 1, 1, 1, 0, 0, 1, 0, 1, 1, 1),None,None,None,(0, 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0),None,None,None,None,None,None,None,(0, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0),None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,(0, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0),None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,(1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None)
B2_ADJF = (None,None,None,(1, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1, 0, 1),None,None,(1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),None,None,None,(1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1),None,(1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1),None,None,None,None,None,None,None,None,None,None,None,(1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,(1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0),None,None,None,None,None,None,None,(0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0),None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,(1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,(1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1),(1, 1, 1, 1, 1, 1, 0, 0, 1, 0, 1, 1, 1),None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,(0, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0),None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,(0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0),None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None,None)

mid_m = 0
n2_m = 0
cen_state = 0
pe = False
pos = 9
tgt_g = 0

def _m0():
    return
def _m_E():
    move(E)
def _m_EE():
    move(E)
    move(E)
def _m_EEN():
    move(E)
    move(E)
    move(N)
def _m_EENN():
    move(E)
    move(E)
    move(N)
    move(N)
def _m_EES():
    move(E)
    move(E)
    move(S)
def _m_EESS():
    move(E)
    move(E)
    move(S)
    move(S)
def _m_EN():
    move(E)
    move(N)
def _m_ENN():
    move(E)
    move(N)
    move(N)
def _m_ES():
    move(E)
    move(S)
def _m_ESS():
    move(E)
    move(S)
    move(S)
def _m_N():
    move(N)
def _m_NN():
    move(N)
    move(N)
def _m_S():
    move(S)
def _m_SS():
    move(S)
    move(S)
def _m_W():
    move(W)
def _m_WN():
    move(W)
    move(N)
def _m_WNN():
    move(W)
    move(N)
    move(N)
def _m_WS():
    move(W)
    move(S)
def _m_WSS():
    move(W)
    move(S)
    move(S)
def _m_WW():
    move(W)
    move(W)
def _m_WWN():
    move(W)
    move(W)
    move(N)
def _m_WWNN():
    move(W)
    move(W)
    move(N)
    move(N)
def _m_WWS():
    move(W)
    move(W)
    move(S)
def _m_WWSS():
    move(W)
    move(W)
    move(S)
    move(S)

BIT_VAL = (1, 2, 4, 8, 16, 32, 64, 128)
PEEK_DIR = (None, N, None, W, None, S, None, E)
ADJ_MAT = (
    (0,1,0,0,0,0,0,1),
    (1,0,1,1,0,0,0,1),
    (0,1,0,1,0,0,0,0),
    (0,1,1,0,1,1,0,0),
    (0,0,0,1,0,1,0,0),
    (0,0,0,1,1,0,1,1),
    (0,0,0,0,0,1,0,1),
    (1,1,0,0,0,1,1,0),
)
DIST = (
    (0,1,2,3,4,3,2,1),
    (1,0,1,2,3,2,3,2),
    (2,1,0,1,2,3,4,3),
    (3,2,1,0,1,2,3,2),
    (4,3,2,1,0,1,2,3),
    (3,2,3,2,1,0,1,2),
    (2,3,4,3,2,1,0,1),
    (1,2,3,2,3,2,1,0),
    (2,1,2,1,2,1,2,1),
    (2,3,3,2,3,3,2,1),
    (1,2,2,3,4,4,3,2),
    (2,1,2,3,3,2,3,3),
    (1,2,3,4,4,3,2,2),
)
D8 = (2, 1, 2, 1, 2, 1, 2, 1)
MFN = (
    (_m0,_m_E,_m_EE,_m_EEN,_m_EENN,_m_ENN,_m_NN,_m_N),
    (_m_W,_m0,_m_E,_m_EN,_m_ENN,_m_NN,_m_WNN,_m_WN),
    (_m_WW,_m_W,_m0,_m_N,_m_NN,_m_WNN,_m_WWNN,_m_WWN),
    (_m_WWS,_m_WS,_m_S,_m0,_m_N,_m_WN,_m_WWN,_m_WW),
    (_m_WWSS,_m_WSS,_m_SS,_m_S,_m0,_m_W,_m_WW,_m_WWS),
    (_m_WSS,_m_SS,_m_ESS,_m_ES,_m_E,_m0,_m_W,_m_WS),
    (_m_SS,_m_ESS,_m_EESS,_m_EES,_m_EE,_m_E,_m0,_m_S),
    (_m_S,_m_ES,_m_EES,_m_EE,_m_EEN,_m_EN,_m_N,_m0),
    (_m_WS,_m_S,_m_ES,_m_E,_m_EN,_m_N,_m_WN,_m_W),
    (_m_ES,_m_EES,_m_WWS,_m_WW,_m_WWN,_m_EEN,_m_EN,_m_E),
    (_m_E,_m_EE,_m_WW,_m_WWN,_m_WWNN,_m_EENN,_m_ENN,_m_EN),
    (_m_WN,_m_N,_m_EN,_m_ENN,_m_ESS,_m_SS,_m_WSS,_m_WNN),
    (_m_N,_m_EN,_m_EEN,_m_EENN,_m_EESS,_m_ESS,_m_SS,_m_NN),
)
TO_CEN = (_m_EN,_m_N,_m_WN,_m_W,_m_WS,_m_S,_m_ES,_m_E,_m0,_m_EE,_m_EEN,_m_NN,_m_ENN)
POP = (
    0,1,1,2,1,2,2,3,1,2,2,3,2,3,3,4,1,2,2,3,2,3,3,4,2,3,3,4,3,4,4,5,
    1,2,2,3,2,3,3,4,2,3,3,4,3,4,4,5,2,3,3,4,3,4,4,5,3,4,4,5,4,5,5,6,
    1,2,2,3,2,3,3,4,2,3,3,4,3,4,4,5,2,3,3,4,3,4,4,5,3,4,4,5,4,5,5,6,
    2,3,3,4,3,4,4,5,3,4,4,5,4,5,5,6,3,4,4,5,4,5,5,6,4,5,5,6,5,6,6,7,
    1,2,2,3,2,3,3,4,2,3,3,4,3,4,4,5,2,3,3,4,3,4,4,5,3,4,4,5,4,5,5,6,
    2,3,3,4,3,4,4,5,3,4,4,5,4,5,5,6,3,4,4,5,4,5,5,6,4,5,5,6,5,6,6,7,
    2,3,3,4,3,4,4,5,3,4,4,5,4,5,5,6,3,4,4,5,4,5,5,6,4,5,5,6,5,6,6,7,
    3,4,4,5,4,5,5,6,4,5,5,6,5,6,6,7,4,5,5,6,5,6,6,7,5,6,6,7,6,7,7,8,
)
FIRST = (
    0,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
    5,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
    6,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
    5,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
    7,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
    5,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
    6,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
    5,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1,0,2,0,1,0,
)
BITS = (
    (),(0,),(1,),(0,1),(2,),(0,2),(1,2),(0,1,2),(3,),(0,3),(1,3),(0,1,3),(2,3),(0,2,3),(1,2,3),(0,1,2,3),
    (4,),(0,4),(1,4),(0,1,4),(2,4),(0,2,4),(1,2,4),(0,1,2,4),(3,4),(0,3,4),(1,3,4),(0,1,3,4),(2,3,4),(0,2,3,4),(1,2,3,4),(0,1,2,3,4),
    (5,),(0,5),(1,5),(0,1,5),(2,5),(0,2,5),(1,2,5),(0,1,2,5),(3,5),(0,3,5),(1,3,5),(0,1,3,5),(2,3,5),(0,2,3,5),(1,2,3,5),(0,1,2,3,5),
    (4,5),(0,4,5),(1,4,5),(0,1,4,5),(2,4,5),(0,2,4,5),(1,2,4,5),(0,1,2,4,5),(3,4,5),(0,3,4,5),(1,3,4,5),(0,1,3,4,5),(2,3,4,5),(0,2,3,4,5),(1,2,3,4,5),(0,1,2,3,4,5),
    (6,),(0,6),(1,6),(0,1,6),(2,6),(0,2,6),(1,2,6),(0,1,2,6),(3,6),(0,3,6),(1,3,6),(0,1,3,6),(2,3,6),(0,2,3,6),(1,2,3,6),(0,1,2,3,6),
    (4,6),(0,4,6),(1,4,6),(0,1,4,6),(2,4,6),(0,2,4,6),(1,2,4,6),(0,1,2,4,6),(3,4,6),(0,3,4,6),(1,3,4,6),(0,1,3,4,6),(2,3,4,6),(0,2,3,4,6),(1,2,3,4,6),(0,1,2,3,4,6),
    (5,6),(0,5,6),(1,5,6),(0,1,5,6),(2,5,6),(0,2,5,6),(1,2,5,6),(0,1,2,5,6),(3,5,6),(0,3,5,6),(1,3,5,6),(0,1,3,5,6),(2,3,5,6),(0,2,3,5,6),(1,2,3,5,6),(0,1,2,3,5,6),
    (4,5,6),(0,4,5,6),(1,4,5,6),(0,1,4,5,6),(2,4,5,6),(0,2,4,5,6),(1,2,4,5,6),(0,1,2,4,5,6),(3,4,5,6),(0,3,4,5,6),(1,3,4,5,6),(0,1,3,4,5,6),(2,3,4,5,6),(0,2,3,4,5,6),(1,2,3,4,5,6),(0,1,2,3,4,5,6),
    (7,),(0,7),(1,7),(0,1,7),(2,7),(0,2,7),(1,2,7),(0,1,2,7),(3,7),(0,3,7),(1,3,7),(0,1,3,7),(2,3,7),(0,2,3,7),(1,2,3,7),(0,1,2,3,7),
    (4,7),(0,4,7),(1,4,7),(0,1,4,7),(2,4,7),(0,2,4,7),(1,2,4,7),(0,1,2,4,7),(3,4,7),(0,3,4,7),(1,3,4,7),(0,1,3,4,7),(2,3,4,7),(0,2,3,4,7),(1,2,3,4,7),(0,1,2,3,4,7),
    (5,7),(0,5,7),(1,5,7),(0,1,5,7),(2,5,7),(0,2,5,7),(1,2,5,7),(0,1,2,5,7),(3,5,7),(0,3,5,7),(1,3,5,7),(0,1,3,5,7),(2,3,5,7),(0,2,3,5,7),(1,2,3,5,7),(0,1,2,3,5,7),
    (4,5,7),(0,4,5,7),(1,4,5,7),(0,1,4,5,7),(2,4,5,7),(0,2,4,5,7),(1,2,4,5,7),(0,1,2,4,5,7),(3,4,5,7),(0,3,4,5,7),(1,3,4,5,7),(0,1,3,4,5,7),(2,3,4,5,7),(0,2,3,4,5,7),(1,2,3,4,5,7),(0,1,2,3,4,5,7),
    (6,7),(0,6,7),(1,6,7),(0,1,6,7),(2,6,7),(0,2,6,7),(1,2,6,7),(0,1,2,6,7),(3,6,7),(0,3,6,7),(1,3,6,7),(0,1,3,6,7),(2,3,6,7),(0,2,3,6,7),(1,2,3,6,7),(0,1,2,3,6,7),
    (4,6,7),(0,4,6,7),(1,4,6,7),(0,1,4,6,7),(2,4,6,7),(0,2,4,6,7),(1,2,4,6,7),(0,1,2,4,6,7),(3,4,6,7),(0,3,4,6,7),(1,3,4,6,7),(0,1,3,4,6,7),(2,3,4,6,7),(0,2,3,4,6,7),(1,2,3,4,6,7),(0,1,2,3,4,6,7),
    (5,6,7),(0,5,6,7),(1,5,6,7),(0,1,5,6,7),(2,5,6,7),(0,2,5,6,7),(1,2,5,6,7),(0,1,2,5,6,7),(3,5,6,7),(0,3,5,6,7),(1,3,5,6,7),(0,1,3,5,6,7),(2,3,5,6,7),(0,2,3,5,6,7),(1,2,3,5,6,7),(0,1,2,3,5,6,7),
    (4,5,6,7),(0,4,5,6,7),(1,4,5,6,7),(0,1,4,5,6,7),(2,4,5,6,7),(0,2,4,5,6,7),(1,2,4,5,6,7),(0,1,2,4,5,6,7),(3,4,5,6,7),(0,3,4,5,6,7),(1,3,4,5,6,7),(0,1,3,4,5,6,7),(2,3,4,5,6,7),(0,2,3,4,5,6,7),(1,2,3,4,5,6,7),(0,1,2,3,4,5,6,7),
)

def repair_cen_l1():
    global pos
    pos = 8
    z = get_pos_z()
    if z == -2:
        dig()
    elif z == -1:
        dig()
        dig()
    elif not z:
        dig()
        dig()
        dig()
    place(Sand)

def s3_repaired():
    global n2_m
    global pos
    while n2_m:
        n2 = POP[n2_m]
        if n2 == 1:
            tgt = FIRST[n2_m]
            MFN[pos][tgt]()
            place(Sand)
            TO_CEN[tgt]()
            place(Sand)
            place(Sand)
            harvest()
            return
        if n2 == 2:
            b0, b1 = BITS[n2_m]
            dp = DIST[pos]
            if B2_S3F[n2_m][pos]:
                MFN[pos][b0]()
                place(Sand)
                MFN[b0][b1]()
                place(Sand)
                TO_CEN[b1]()
            else:
                MFN[pos][b1]()
                place(Sand)
                MFN[b1][b0]()
                place(Sand)
                TO_CEN[b0]()
            place(Sand)
            place(Sand)
            harvest()
            return
        if n2 == 3:
            a, b, c = BITS[n2_m]
            dp = DIST[pos]
            dab = DIST[a][b]
            dac = DIST[a][c]
            dbc = DIST[b][c]
            best = dp[a] + dab + dbc + D8[c]
            o0 = a
            o1 = b
            o2 = c
            v = dp[a] + dac + dbc + D8[b]
            if v < best:
                best = v
                o0 = a
                o1 = c
                o2 = b
            v = dp[b] + dab + dac + D8[c]
            if v < best:
                best = v
                o0 = b
                o1 = a
                o2 = c
            v = dp[b] + dbc + dac + D8[a]
            if v < best:
                best = v
                o0 = b
                o1 = c
                o2 = a
            v = dp[c] + dac + dab + D8[b]
            if v < best:
                best = v
                o0 = c
                o1 = a
                o2 = b
            v = dp[c] + dbc + dab + D8[a]
            if v < best:
                best = v
                o0 = c
                o1 = b
                o2 = a
            MFN[pos][o0]()
            place(Sand)
            MFN[o0][o1]()
            place(Sand)
            MFN[o1][o2]()
            place(Sand)
            TO_CEN[o2]()
            place(Sand)
            place(Sand)
            harvest()
            return
        bs = BITS[n2_m]
        dp = DIST[pos]
        tgt = bs[0]
        best_d = 99
        for k in bs:
            dk = dp[k]
            if dk < best_d:
                best_d = dk
                tgt = k
        n2_m -= BIT_VAL[tgt]
        MFN[pos][tgt]()
        pos = tgt
        place(Sand)
    TO_CEN[pos]()
    place(Sand)
    place(Sand)
    harvest()

def s3_intact():
    global n2_m
    global pos
    while n2_m:
        n2 = POP[n2_m]
        if n2 == 1:
            tgt = FIRST[n2_m]
            MFN[pos][tgt]()
            place(Sand)
            if get_pos_z() == -3:
                TO_CEN[tgt]()
                harvest()
                return
            TO_CEN[tgt]()
            if get_entity_type() != Sunflower:
                place(Sand)
            harvest()
            return
        if n2 == 2:
            b0, b1 = BITS[n2_m]
            dp = DIST[pos]
            if B2_S3F[n2_m][pos]:
                MFN[pos][b0]()
                place(Sand)
                MFN[b0][b1]()
                place(Sand)
                if get_pos_z() == -3:
                    TO_CEN[b1]()
                    harvest()
                    return
                TO_CEN[b1]()
            else:
                MFN[pos][b1]()
                place(Sand)
                MFN[b1][b0]()
                place(Sand)
                if get_pos_z() == -3:
                    TO_CEN[b0]()
                    harvest()
                    return
                TO_CEN[b0]()
            if get_entity_type() != Sunflower:
                place(Sand)
            harvest()
            return
        if n2 == 3:
            a, b, c = BITS[n2_m]
            dp = DIST[pos]
            dab = DIST[a][b]
            dac = DIST[a][c]
            dbc = DIST[b][c]
            best = dp[a] + dab + dbc + D8[c]
            o0 = a
            o1 = b
            o2 = c
            v = dp[a] + dac + dbc + D8[b]
            if v < best:
                best = v
                o0 = a
                o1 = c
                o2 = b
            v = dp[b] + dab + dac + D8[c]
            if v < best:
                best = v
                o0 = b
                o1 = a
                o2 = c
            v = dp[b] + dbc + dac + D8[a]
            if v < best:
                best = v
                o0 = b
                o1 = c
                o2 = a
            v = dp[c] + dac + dab + D8[b]
            if v < best:
                best = v
                o0 = c
                o1 = a
                o2 = b
            v = dp[c] + dbc + dab + D8[a]
            if v < best:
                best = v
                o0 = c
                o1 = b
                o2 = a
            MFN[pos][o0]()
            place(Sand)
            MFN[o0][o1]()
            place(Sand)
            MFN[o1][o2]()
            place(Sand)
            if get_pos_z() == -3:
                TO_CEN[o2]()
                harvest()
                return
            TO_CEN[o2]()
            if get_entity_type() != Sunflower:
                place(Sand)
            harvest()
            return
        bs = BITS[n2_m]
        dp = DIST[pos]
        tgt = bs[0]
        best_d = 99
        for k in bs:
            dk = dp[k]
            if dk < best_d:
                best_d = dk
                tgt = k
        n2_m -= BIT_VAL[tgt]
        MFN[pos][tgt]()
        pos = tgt
        place(Sand)
    TO_CEN[pos]()
    if get_entity_type() != Sunflower:
        place(Sand)
    harvest()

def s3_cen0():
    global n2_m
    global pos
    if n2_m:
        if pos < 8:
            if (n2_m // BIT_VAL[pos]) % 2:
                place(Sand)
                z = get_pos_z()
                if z == -3:
                    TO_CEN[pos]()
                    harvest()
                    return
                if z == -1:
                    n2_m -= BIT_VAL[pos]
                    s3_intact()
                    return
                TO_CEN[pos]()
                repair_cen_l1()
                s3_repaired()
                return
        n2 = POP[n2_m]
        if n2 == 1:
            tgt = FIRST[n2_m]
            MFN[pos][tgt]()
            place(Sand)
            z = get_pos_z()
            if z == -3:
                TO_CEN[tgt]()
                harvest()
                return
            if z == -1:
                TO_CEN[tgt]()
                if get_entity_type() != Sunflower:
                    place(Sand)
                harvest()
                return
            TO_CEN[tgt]()
            repair_cen_l1()
            MFN[8][tgt]()
            place(Sand)
            TO_CEN[tgt]()
            place(Sand)
            place(Sand)
            harvest()
            return
        if n2 == 2:
            b0, b1 = BITS[n2_m]
            dp = DIST[pos]
            if B2_S3F[n2_m][pos]:
                tgt = b0
                rem = BIT_VAL[b1]
            else:
                tgt = b1
                rem = BIT_VAL[b0]
        else:
            bs = BITS[n2_m]
            dp = DIST[pos]
            tgt = bs[0]
            best_d = 99
            for k in bs:
                dk = dp[k]
                if dk < best_d:
                    best_d = dk
                    tgt = k
            rem = n2_m - BIT_VAL[tgt]
        MFN[pos][tgt]()
        pos = tgt
        place(Sand)
        if get_pos_z() == -1:
            n2_m = rem
            s3_intact()
            return
        TO_CEN[pos]()
        repair_cen_l1()
        s3_repaired()
        return
    TO_CEN[pos]()
    if get_entity_type() != Sunflower:
        g = get_ground_type()
        if g == Sand:
            place(Sand)
        else:
            if g != Limestone:
                while get_pos_z() != -3:
                    dig()
            place(Sand)
            place(Sand)
            place(Sand)
    harvest()

def s2_repaired():
    global mid_m
    global n2_m
    global pos
    while mid_m:
        n_rem = POP[mid_m]
        if n_rem == 1:
            tgt = FIRST[mid_m]
            if not n2_m:
                MFN[pos][tgt]()
                if get_pos_z() == -1:
                    dig()
                dig()
                place(Sand)
                place(Sand)
                TO_CEN[tgt]()
                place(Sand)
                place(Sand)
                harvest()
                return
            n2c = POP[n2_m]
            if n2c == 1:
                q = FIRST[n2_m]
                if not ADJ_MAT[tgt][q]:
                    dp = DIST[pos]
                    if dp[q] + D8[tgt] < dp[tgt] + D8[q]:
                        MFN[pos][q]()
                        place(Sand)
                        MFN[q][tgt]()
                        if get_pos_z() == -1:
                            dig()
                        dig()
                        place(Sand)
                        place(Sand)
                        TO_CEN[tgt]()
                        place(Sand)
                        place(Sand)
                        harvest()
                        return
                MFN[pos][tgt]()
                if get_pos_z() == -1:
                    dig()
                dig()
                place(Sand)
                place(Sand)
                MFN[tgt][q]()
                place(Sand)
                TO_CEN[q]()
                place(Sand)
                place(Sand)
                harvest()
                return
            if n2c == 2:
                q0, q1 = BITS[n2_m]
                dp = DIST[pos]
                adj_t = ADJ_MAT[tgt]
                dt = dp[tgt]
                d01 = DIST[q0][q1]
                dt0 = DIST[tgt][q0]
                dt1 = DIST[tgt][q1]
                best = dt + dt0 + d01 + D8[q1]
                mode = 0
                v = dt + dt1 + d01 + D8[q0]
                if v < best:
                    best = v
                    mode = 1
                if not adj_t[q0]:
                    dq0 = dp[q0]
                    v = dq0 + dt0 + dt1 + D8[q1]
                    if v < best:
                        best = v
                        mode = 2
                    if not adj_t[q1]:
                        v = dq0 + d01 + dt1 + D8[tgt]
                        if v < best:
                            best = v
                            mode = 3
                if not adj_t[q1]:
                    dq1 = dp[q1]
                    v = dq1 + dt1 + dt0 + D8[q0]
                    if v < best:
                        best = v
                        mode = 4
                    if not adj_t[q0]:
                        v = dq1 + d01 + dt0 + D8[tgt]
                        if v < best:
                            best = v
                            mode = 5
                if not mode:
                    MFN[pos][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    MFN[tgt][q0]()
                    place(Sand)
                    MFN[q0][q1]()
                    place(Sand)
                    end_p = q1
                elif mode == 1:
                    MFN[pos][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    MFN[tgt][q1]()
                    place(Sand)
                    MFN[q1][q0]()
                    place(Sand)
                    end_p = q0
                elif mode == 2:
                    MFN[pos][q0]()
                    place(Sand)
                    MFN[q0][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    MFN[tgt][q1]()
                    place(Sand)
                    end_p = q1
                elif mode == 3:
                    MFN[pos][q0]()
                    place(Sand)
                    MFN[q0][q1]()
                    place(Sand)
                    MFN[q1][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    end_p = tgt
                elif mode == 4:
                    MFN[pos][q1]()
                    place(Sand)
                    MFN[q1][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    MFN[tgt][q0]()
                    place(Sand)
                    end_p = q0
                else:
                    MFN[pos][q1]()
                    place(Sand)
                    MFN[q1][q0]()
                    place(Sand)
                    MFN[q0][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    end_p = tgt
                TO_CEN[end_p]()
                place(Sand)
                place(Sand)
                harvest()
                return
            MFN[pos][tgt]()
            pos = tgt
            if get_pos_z() == -1:
                dig()
            dig()
            place(Sand)
            place(Sand)
            s3_repaired()
            return
        if n_rem == 2:
            b0, b1 = BITS[mid_m]
            dp = DIST[pos]
            d0 = dp[b0]
            d1 = dp[b1]
            if ADJ_MAT[b0][b1]:
                if not n2_m:
                    if B2_ADJF[mid_m][pos]:
                        tgt = b0
                        oth = b1
                    else:
                        tgt = b1
                        oth = b0
                    MFN[pos][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    MFN[tgt][oth]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    MFN[oth][tgt]()
                    place(Sand)
                    TO_CEN[tgt]()
                    place(Sand)
                    place(Sand)
                    harvest()
                    return
                elif POP[n2_m] == 1:
                    q = FIRST[n2_m]
                    d01 = DIST[b0][b1]
                    dq0 = DIST[b0][q]
                    dq1 = DIST[b1][q]
                    t0a = d01 + dq0 + D8[q]
                    t0b = dq1 + dq0 + D8[b0]
                    if t0a <= t0b:
                        c0 = d0 + d01 + t0a
                    else:
                        c0 = d0 + d01 + t0b
                    t1a = d01 + dq1 + D8[q]
                    t1b = dq0 + dq1 + D8[b1]
                    if t1a <= t1b:
                        c1 = d1 + d01 + t1a
                    else:
                        c1 = d1 + d01 + t1b
                    if c0 <= c1:
                        best = c0
                        tgt = b0
                        oth = b1
                    else:
                        best = c1
                        tgt = b1
                        oth = b0
                    if not ADJ_MAT[q][b0]:
                        if not ADJ_MAT[q][b1]:
                            pq = dp[q]
                            cq0 = pq + dq0 + d01 + d01 + D8[b0]
                            cq1 = pq + dq1 + d01 + d01 + D8[b1]
                            if cq0 < best:
                                if cq0 <= cq1:
                                    MFN[pos][q]()
                                    place(Sand)
                                    MFN[q][b0]()
                                    if get_pos_z() == -1:
                                        dig()
                                    dig()
                                    place(Sand)
                                    MFN[b0][b1]()
                                    if get_pos_z() == -1:
                                        dig()
                                    dig()
                                    place(Sand)
                                    place(Sand)
                                    MFN[b1][b0]()
                                    place(Sand)
                                    TO_CEN[b0]()
                                    place(Sand)
                                    place(Sand)
                                    harvest()
                                    return
                            if cq1 < best:
                                MFN[pos][q]()
                                place(Sand)
                                MFN[q][b1]()
                                if get_pos_z() == -1:
                                    dig()
                                dig()
                                place(Sand)
                                MFN[b1][b0]()
                                if get_pos_z() == -1:
                                    dig()
                                dig()
                                place(Sand)
                                place(Sand)
                                MFN[b0][b1]()
                                place(Sand)
                                TO_CEN[b1]()
                                place(Sand)
                                place(Sand)
                                harvest()
                                return
                else:
                    if B2_ADJF[mid_m][pos]:
                        tgt = b0
                        oth = b1
                    else:
                        tgt = b1
                        oth = b0
                MFN[pos][tgt]()
                if get_pos_z() == -1:
                    dig()
                dig()
                place(Sand)
                n2_m += BIT_VAL[tgt]
                MFN[tgt][oth]()
                pos = oth
                if get_pos_z() == -1:
                    dig()
                dig()
                place(Sand)
                place(Sand)
                s3_repaired()
                return
            else:
                if not n2_m:
                    if B2_S3F[mid_m][pos]:
                        tgt = b0
                        oth = b1
                    else:
                        tgt = b1
                        oth = b0
                    MFN[pos][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    MFN[tgt][oth]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    TO_CEN[oth]()
                    place(Sand)
                    place(Sand)
                    harvest()
                    return
                elif POP[n2_m] == 1:
                    q = FIRST[n2_m]
                    d01 = DIST[b0][b1]
                    dq0 = DIST[b0][q]
                    dq1 = DIST[b1][q]
                    c0 = d0 + d01 + dq1 + D8[q]
                    c1 = d1 + d01 + dq0 + D8[q]
                    if c0 <= c1:
                        best = c0
                        tgt = b0
                        oth = b1
                    else:
                        best = c1
                        tgt = b1
                        oth = b0
                    if not ADJ_MAT[q][b0]:
                        if not ADJ_MAT[q][b1]:
                            pq = dp[q]
                            cq0 = pq + dq0 + d01 + D8[b1]
                            cq1 = pq + dq1 + d01 + D8[b0]
                            if cq0 < best:
                                if cq0 <= cq1:
                                    MFN[pos][q]()
                                    place(Sand)
                                    MFN[q][b0]()
                                    if get_pos_z() == -1:
                                        dig()
                                    dig()
                                    place(Sand)
                                    place(Sand)
                                    MFN[b0][b1]()
                                    if get_pos_z() == -1:
                                        dig()
                                    dig()
                                    place(Sand)
                                    place(Sand)
                                    TO_CEN[b1]()
                                    place(Sand)
                                    place(Sand)
                                    harvest()
                                    return
                            if cq1 < best:
                                MFN[pos][q]()
                                place(Sand)
                                MFN[q][b1]()
                                if get_pos_z() == -1:
                                    dig()
                                dig()
                                place(Sand)
                                place(Sand)
                                MFN[b1][b0]()
                                if get_pos_z() == -1:
                                    dig()
                                dig()
                                place(Sand)
                                place(Sand)
                                TO_CEN[b0]()
                                place(Sand)
                                place(Sand)
                                harvest()
                                return
                    MFN[pos][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    MFN[tgt][oth]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    MFN[oth][q]()
                    place(Sand)
                    TO_CEN[q]()
                    place(Sand)
                    place(Sand)
                    harvest()
                    return
                else:
                    if B2_S3F[mid_m][pos]:
                        tgt = b0
                        oth = b1
                    else:
                        tgt = b1
                        oth = b0
                MFN[pos][tgt]()
                if get_pos_z() == -1:
                    dig()
                dig()
                place(Sand)
                place(Sand)
                MFN[tgt][oth]()
                pos = oth
                if get_pos_z() == -1:
                    dig()
                dig()
                place(Sand)
                place(Sand)
                s3_repaired()
                return
        if n_rem == 3:
            if not n2_m:
                tgt = B3_0[mid_m][pos]
            else:
                a, b, c = BITS[mid_m]
                dp = DIST[pos]
                best_c = 999
                tgt = a
                for x, y, z in ((a, b, c), (a, c, b), (b, a, c), (b, c, a), (c, a, b), (c, b, a)):
                    cost = dp[x] + DIST[x][y] + DIST[y][z]
                    r_m = n2_m
                    ax = ADJ_MAT[x]
                    if ax[y]:
                        r_m += BIT_VAL[x]
                    elif ax[z]:
                        r_m += BIT_VAL[x]
                    if ADJ_MAT[y][z]:
                        r_m += BIT_VAL[y]
                    rn = POP[r_m]
                    if not rn:
                        cost += D8[z]
                    elif rn == 1:
                        q = FIRST[r_m]
                        cost += DIST[z][q] + D8[q]
                    elif rn == 2:
                        r0, r1 = BITS[r_m]
                        dz = DIST[z]
                        ta = dz[r0] + DIST[r0][r1] + D8[r1]
                        tb = dz[r1] + DIST[r1][r0] + D8[r0]
                        if ta <= tb:
                            cost += ta
                        else:
                            cost += tb
                    else:
                        dz = DIST[z]
                        md = 99
                        for rk in BITS[r_m]:
                            dk = dz[rk]
                            if dk < md:
                                md = dk
                        cost += md + rn
                    if cost < best_c:
                        best_c = cost
                        tgt = x
        else:
            bs = BITS[mid_m]
            dp = DIST[pos]
            tgt = bs[0]
            best_sc = 999
            for k in bs:
                sc = dp[k] * 4
                iso = True
                ak_r = ADJ_MAT[k]
                for ak in bs:
                    if ak_r[ak]:
                        iso = False
                        break
                if iso:
                    sc -= 1
                if sc < best_sc:
                    best_sc = sc
                    tgt = k
        mid_m -= BIT_VAL[tgt]
        MFN[pos][tgt]()
        pos = tgt
        if get_pos_z() == -1:
            dig()
        dig()
        place(Sand)
        if not HAS_ADJ[tgt][mid_m]:
            place(Sand)
        else:
            n2_m += BIT_VAL[tgt]
    s3_repaired()

def s2_intact():
    global mid_m
    global n2_m
    global pos
    while mid_m:
        n_rem = POP[mid_m]
        if n_rem == 1:
            tgt = FIRST[mid_m]
            if not n2_m:
                MFN[pos][tgt]()
                if get_pos_z() == -1:
                    dig()
                dig()
                place(Sand)
                place(Sand)
                if get_pos_z() == -3:
                    TO_CEN[tgt]()
                    harvest()
                    return
                TO_CEN[tgt]()
                if get_entity_type() != Sunflower:
                    place(Sand)
                harvest()
                return
            n2c = POP[n2_m]
            if n2c == 1:
                q = FIRST[n2_m]
                if not ADJ_MAT[tgt][q]:
                    dp = DIST[pos]
                    if dp[q] + D8[tgt] < dp[tgt] + D8[q]:
                        MFN[pos][q]()
                        place(Sand)
                        MFN[q][tgt]()
                        if get_pos_z() == -1:
                            dig()
                        dig()
                        place(Sand)
                        place(Sand)
                        if get_pos_z() == -3:
                            TO_CEN[tgt]()
                            harvest()
                            return
                        TO_CEN[tgt]()
                        if get_entity_type() != Sunflower:
                            place(Sand)
                        harvest()
                        return
                MFN[pos][tgt]()
                if get_pos_z() == -1:
                    dig()
                dig()
                place(Sand)
                place(Sand)
                MFN[tgt][q]()
                place(Sand)
                if get_pos_z() == -3:
                    TO_CEN[q]()
                    harvest()
                    return
                TO_CEN[q]()
                if get_entity_type() != Sunflower:
                    place(Sand)
                harvest()
                return
            if n2c == 2:
                q0, q1 = BITS[n2_m]
                dp = DIST[pos]
                adj_t = ADJ_MAT[tgt]
                dt = dp[tgt]
                d01 = DIST[q0][q1]
                dt0 = DIST[tgt][q0]
                dt1 = DIST[tgt][q1]
                best = dt + dt0 + d01 + D8[q1]
                mode = 0
                v = dt + dt1 + d01 + D8[q0]
                if v < best:
                    best = v
                    mode = 1
                if not adj_t[q0]:
                    dq0 = dp[q0]
                    v = dq0 + dt0 + dt1 + D8[q1]
                    if v < best:
                        best = v
                        mode = 2
                    if not adj_t[q1]:
                        v = dq0 + d01 + dt1 + D8[tgt]
                        if v < best:
                            best = v
                            mode = 3
                if not adj_t[q1]:
                    dq1 = dp[q1]
                    v = dq1 + dt1 + dt0 + D8[q0]
                    if v < best:
                        best = v
                        mode = 4
                    if not adj_t[q0]:
                        v = dq1 + d01 + dt0 + D8[tgt]
                        if v < best:
                            best = v
                            mode = 5
                if not mode:
                    MFN[pos][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    MFN[tgt][q0]()
                    place(Sand)
                    MFN[q0][q1]()
                    place(Sand)
                    end_p = q1
                elif mode == 1:
                    MFN[pos][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    MFN[tgt][q1]()
                    place(Sand)
                    MFN[q1][q0]()
                    place(Sand)
                    end_p = q0
                elif mode == 2:
                    MFN[pos][q0]()
                    place(Sand)
                    MFN[q0][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    MFN[tgt][q1]()
                    place(Sand)
                    end_p = q1
                elif mode == 3:
                    MFN[pos][q0]()
                    place(Sand)
                    MFN[q0][q1]()
                    place(Sand)
                    MFN[q1][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    end_p = tgt
                elif mode == 4:
                    MFN[pos][q1]()
                    place(Sand)
                    MFN[q1][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    MFN[tgt][q0]()
                    place(Sand)
                    end_p = q0
                else:
                    MFN[pos][q1]()
                    place(Sand)
                    MFN[q1][q0]()
                    place(Sand)
                    MFN[q0][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    end_p = tgt
                if get_pos_z() == -3:
                    TO_CEN[end_p]()
                    harvest()
                    return
                TO_CEN[end_p]()
                if get_entity_type() != Sunflower:
                    place(Sand)
                harvest()
                return
            MFN[pos][tgt]()
            pos = tgt
            if get_pos_z() == -1:
                dig()
            dig()
            place(Sand)
            place(Sand)
            s3_intact()
            return
        if n_rem == 2:
            b0, b1 = BITS[mid_m]
            dp = DIST[pos]
            d0 = dp[b0]
            d1 = dp[b1]
            if ADJ_MAT[b0][b1]:
                if not n2_m:
                    if B2_ADJF[mid_m][pos]:
                        tgt = b0
                        oth = b1
                    else:
                        tgt = b1
                        oth = b0
                    MFN[pos][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    MFN[tgt][oth]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    MFN[oth][tgt]()
                    place(Sand)
                    if get_pos_z() == -3:
                        TO_CEN[tgt]()
                        harvest()
                        return
                    TO_CEN[tgt]()
                    if get_entity_type() != Sunflower:
                        place(Sand)
                    harvest()
                    return
                elif POP[n2_m] == 1:
                    q = FIRST[n2_m]
                    d01 = DIST[b0][b1]
                    dq0 = DIST[b0][q]
                    dq1 = DIST[b1][q]
                    t0a = d01 + dq0 + D8[q]
                    t0b = dq1 + dq0 + D8[b0]
                    if t0a <= t0b:
                        c0 = d0 + d01 + t0a
                    else:
                        c0 = d0 + d01 + t0b
                    t1a = d01 + dq1 + D8[q]
                    t1b = dq0 + dq1 + D8[b1]
                    if t1a <= t1b:
                        c1 = d1 + d01 + t1a
                    else:
                        c1 = d1 + d01 + t1b
                    if c0 <= c1:
                        best = c0
                        tgt = b0
                        oth = b1
                    else:
                        best = c1
                        tgt = b1
                        oth = b0
                    if not ADJ_MAT[q][b0]:
                        if not ADJ_MAT[q][b1]:
                            pq = dp[q]
                            cq0 = pq + dq0 + d01 + d01 + D8[b0]
                            cq1 = pq + dq1 + d01 + d01 + D8[b1]
                            if cq0 < best:
                                if cq0 <= cq1:
                                    MFN[pos][q]()
                                    place(Sand)
                                    MFN[q][b0]()
                                    if get_pos_z() == -1:
                                        dig()
                                    dig()
                                    place(Sand)
                                    MFN[b0][b1]()
                                    if get_pos_z() == -1:
                                        dig()
                                    dig()
                                    place(Sand)
                                    place(Sand)
                                    MFN[b1][b0]()
                                    place(Sand)
                                    if get_pos_z() == -3:
                                        TO_CEN[b0]()
                                        harvest()
                                        return
                                    TO_CEN[b0]()
                                    if get_entity_type() != Sunflower:
                                        place(Sand)
                                    harvest()
                                    return
                            if cq1 < best:
                                MFN[pos][q]()
                                place(Sand)
                                MFN[q][b1]()
                                if get_pos_z() == -1:
                                    dig()
                                dig()
                                place(Sand)
                                MFN[b1][b0]()
                                if get_pos_z() == -1:
                                    dig()
                                dig()
                                place(Sand)
                                place(Sand)
                                MFN[b0][b1]()
                                place(Sand)
                                if get_pos_z() == -3:
                                    TO_CEN[b1]()
                                    harvest()
                                    return
                                TO_CEN[b1]()
                                if get_entity_type() != Sunflower:
                                    place(Sand)
                                harvest()
                                return
                else:
                    if B2_ADJF[mid_m][pos]:
                        tgt = b0
                        oth = b1
                    else:
                        tgt = b1
                        oth = b0
                MFN[pos][tgt]()
                if get_pos_z() == -1:
                    dig()
                dig()
                place(Sand)
                n2_m += BIT_VAL[tgt]
                MFN[tgt][oth]()
                pos = oth
                if get_pos_z() == -1:
                    dig()
                dig()
                place(Sand)
                place(Sand)
                s3_intact()
                return
            else:
                if not n2_m:
                    if B2_S3F[mid_m][pos]:
                        tgt = b0
                        oth = b1
                    else:
                        tgt = b1
                        oth = b0
                    MFN[pos][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    MFN[tgt][oth]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    if get_pos_z() == -3:
                        TO_CEN[oth]()
                        harvest()
                        return
                    TO_CEN[oth]()
                    if get_entity_type() != Sunflower:
                        place(Sand)
                    harvest()
                    return
                elif POP[n2_m] == 1:
                    q = FIRST[n2_m]
                    d01 = DIST[b0][b1]
                    dq0 = DIST[b0][q]
                    dq1 = DIST[b1][q]
                    c0 = d0 + d01 + dq1 + D8[q]
                    c1 = d1 + d01 + dq0 + D8[q]
                    if c0 <= c1:
                        best = c0
                        tgt = b0
                        oth = b1
                    else:
                        best = c1
                        tgt = b1
                        oth = b0
                    if not ADJ_MAT[q][b0]:
                        if not ADJ_MAT[q][b1]:
                            pq = dp[q]
                            cq0 = pq + dq0 + d01 + D8[b1]
                            cq1 = pq + dq1 + d01 + D8[b0]
                            if cq0 < best:
                                if cq0 <= cq1:
                                    MFN[pos][q]()
                                    place(Sand)
                                    MFN[q][b0]()
                                    if get_pos_z() == -1:
                                        dig()
                                    dig()
                                    place(Sand)
                                    place(Sand)
                                    MFN[b0][b1]()
                                    if get_pos_z() == -1:
                                        dig()
                                    dig()
                                    place(Sand)
                                    place(Sand)
                                    if get_pos_z() == -3:
                                        TO_CEN[b1]()
                                        harvest()
                                        return
                                    TO_CEN[b1]()
                                    if get_entity_type() != Sunflower:
                                        place(Sand)
                                    harvest()
                                    return
                            if cq1 < best:
                                MFN[pos][q]()
                                place(Sand)
                                MFN[q][b1]()
                                if get_pos_z() == -1:
                                    dig()
                                dig()
                                place(Sand)
                                place(Sand)
                                MFN[b1][b0]()
                                if get_pos_z() == -1:
                                    dig()
                                dig()
                                place(Sand)
                                place(Sand)
                                if get_pos_z() == -3:
                                    TO_CEN[b0]()
                                    harvest()
                                    return
                                TO_CEN[b0]()
                                if get_entity_type() != Sunflower:
                                    place(Sand)
                                harvest()
                                return
                    MFN[pos][tgt]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    MFN[tgt][oth]()
                    if get_pos_z() == -1:
                        dig()
                    dig()
                    place(Sand)
                    place(Sand)
                    MFN[oth][q]()
                    place(Sand)
                    if get_pos_z() == -3:
                        TO_CEN[q]()
                        harvest()
                        return
                    TO_CEN[q]()
                    if get_entity_type() != Sunflower:
                        place(Sand)
                    harvest()
                    return
                else:
                    if B2_S3F[mid_m][pos]:
                        tgt = b0
                        oth = b1
                    else:
                        tgt = b1
                        oth = b0
                MFN[pos][tgt]()
                if get_pos_z() == -1:
                    dig()
                dig()
                place(Sand)
                place(Sand)
                MFN[tgt][oth]()
                pos = oth
                if get_pos_z() == -1:
                    dig()
                dig()
                place(Sand)
                place(Sand)
                s3_intact()
                return
        if n_rem == 3:
            if not n2_m:
                tgt = B3_0[mid_m][pos]
            else:
                a, b, c = BITS[mid_m]
                dp = DIST[pos]
                best_c = 999
                tgt = a
                for x, y, z in ((a, b, c), (a, c, b), (b, a, c), (b, c, a), (c, a, b), (c, b, a)):
                    cost = dp[x] + DIST[x][y] + DIST[y][z]
                    r_m = n2_m
                    ax = ADJ_MAT[x]
                    if ax[y]:
                        r_m += BIT_VAL[x]
                    elif ax[z]:
                        r_m += BIT_VAL[x]
                    if ADJ_MAT[y][z]:
                        r_m += BIT_VAL[y]
                    rn = POP[r_m]
                    if not rn:
                        cost += D8[z]
                    elif rn == 1:
                        q = FIRST[r_m]
                        cost += DIST[z][q] + D8[q]
                    elif rn == 2:
                        r0, r1 = BITS[r_m]
                        dz = DIST[z]
                        ta = dz[r0] + DIST[r0][r1] + D8[r1]
                        tb = dz[r1] + DIST[r1][r0] + D8[r0]
                        if ta <= tb:
                            cost += ta
                        else:
                            cost += tb
                    else:
                        dz = DIST[z]
                        md = 99
                        for rk in BITS[r_m]:
                            dk = dz[rk]
                            if dk < md:
                                md = dk
                        cost += md + rn
                    if cost < best_c:
                        best_c = cost
                        tgt = x
        else:
            bs = BITS[mid_m]
            dp = DIST[pos]
            tgt = bs[0]
            best_sc = 999
            for k in bs:
                sc = dp[k] * 4
                iso = True
                ak_r = ADJ_MAT[k]
                for ak in bs:
                    if ak_r[ak]:
                        iso = False
                        break
                if iso:
                    sc -= 1
                if sc < best_sc:
                    best_sc = sc
                    tgt = k
        mid_m -= BIT_VAL[tgt]
        MFN[pos][tgt]()
        pos = tgt
        if get_pos_z() == -1:
            dig()
        dig()
        place(Sand)
        if not HAS_ADJ[tgt][mid_m]:
            place(Sand)
        else:
            n2_m += BIT_VAL[tgt]
    s3_intact()

def s2_cen2():
    global mid_m
    global n2_m
    global pos
    while mid_m:
        n_rem = POP[mid_m]
        if n_rem == 1:
            tgt = FIRST[mid_m]
            MFN[pos][tgt]()
            if get_pos_z() == -1:
                dig()
            dig()
            place(Sand)
            n2_m += BIT_VAL[tgt]
            TO_CEN[tgt]()
            repair_cen_l1()
            s3_repaired()
            return
        bs = BITS[mid_m]
        dp = DIST[pos]
        tgt = bs[0]
        best_d = 99
        for k in bs:
            dk = dp[k]
            if dk < best_d:
                best_d = dk
                tgt = k
        mid_m -= BIT_VAL[tgt]
        MFN[pos][tgt]()
        pos = tgt
        if get_pos_z() == -1:
            dig()
        dig()
        place(Sand)
        n2_m += BIT_VAL[tgt]
        if tgt % 2:
            TO_CEN[tgt]()
            repair_cen_l1()
            s2_repaired()
            return
    TO_CEN[pos]()
    repair_cen_l1()
    s3_repaired()

def s2_cen0():
    global mid_m
    global n2_m
    global pos
    while mid_m:
        n_rem = POP[mid_m]
        if n_rem == 1:
            tgt = FIRST[mid_m]
            MFN[pos][tgt]()
            pos = tgt
            if get_pos_z() == -1:
                dig()
            dig()
            place(Sand)
            pd = PEEK_DIR[tgt]
            if pd != None:
                if get_ground_type(pd) == Sand:
                    place(Sand)
                    if not n2_m:
                        if get_pos_z() == -3:
                            TO_CEN[tgt]()
                            harvest()
                            return
                        TO_CEN[tgt]()
                        if get_entity_type() != Sunflower:
                            place(Sand)
                        harvest()
                        return
                    s3_intact()
                    return
                n2_m += BIT_VAL[tgt]
                TO_CEN[tgt]()
                repair_cen_l1()
                s3_repaired()
                return
            place(Sand)
            z = get_pos_z()
            if z == -3:
                TO_CEN[tgt]()
                harvest()
                return
            if z == -1:
                s3_intact()
                return
            n2_m += BIT_VAL[tgt]
            TO_CEN[tgt]()
            repair_cen_l1()
            s3_repaired()
            return
        if n_rem == 2:
            b0, b1 = BITS[mid_m]
            dp = DIST[pos]
            d0 = dp[b0]
            d1 = dp[b1]
            if ADJ_MAT[b0][b1]:
                if not n2_m:
                    if B2_ADJF[mid_m][pos]:
                        tgt = b0
                    else:
                        tgt = b1
                elif POP[n2_m] == 1:
                    q = FIRST[n2_m]
                    d01 = DIST[b0][b1]
                    dq0 = DIST[b0][q]
                    dq1 = DIST[b1][q]
                    t0a = d01 + dq0 + D8[q]
                    t0b = dq1 + dq0 + D8[b0]
                    if t0a <= t0b:
                        c0 = d0 + t0a
                    else:
                        c0 = d0 + t0b
                    t1a = d01 + dq1 + D8[q]
                    t1b = dq0 + dq1 + D8[b1]
                    if t1a <= t1b:
                        c1 = d1 + t1a
                    else:
                        c1 = d1 + t1b
                    if c0 <= c1:
                        tgt = b0
                    else:
                        tgt = b1
                else:
                    if B2_ADJF[mid_m][pos]:
                        tgt = b0
                    else:
                        tgt = b1
            else:
                if not n2_m:
                    if B2_S3F[mid_m][pos]:
                        tgt = b0
                    else:
                        tgt = b1
                elif POP[n2_m] == 1:
                    q = FIRST[n2_m]
                    if d0 + DIST[b1][q] <= d1 + DIST[b0][q]:
                        tgt = b0
                    else:
                        tgt = b1
                else:
                    if B2_S3F[mid_m][pos]:
                        tgt = b0
                    else:
                        tgt = b1
            if tgt == b0:
                mid_m = BIT_VAL[b1]
            else:
                mid_m = BIT_VAL[b0]
        elif n_rem == 3:
            if not n2_m:
                tgt = B3_0[mid_m][pos]
            else:
                a, b, c = BITS[mid_m]
                dp = DIST[pos]
                best_c = 999
                tgt = a
                for x, y, z in ((a, b, c), (a, c, b), (b, a, c), (b, c, a), (c, a, b), (c, b, a)):
                    cost = dp[x] + DIST[x][y] + DIST[y][z]
                    r_m = n2_m
                    ax = ADJ_MAT[x]
                    if ax[y]:
                        r_m += BIT_VAL[x]
                    elif ax[z]:
                        r_m += BIT_VAL[x]
                    if ADJ_MAT[y][z]:
                        r_m += BIT_VAL[y]
                    rn = POP[r_m]
                    if not rn:
                        cost += D8[z]
                    elif rn == 1:
                        q = FIRST[r_m]
                        cost += DIST[z][q] + D8[q]
                    elif rn == 2:
                        r0, r1 = BITS[r_m]
                        dz = DIST[z]
                        ta = dz[r0] + DIST[r0][r1] + D8[r1]
                        tb = dz[r1] + DIST[r1][r0] + D8[r0]
                        if ta <= tb:
                            cost += ta
                        else:
                            cost += tb
                    else:
                        dz = DIST[z]
                        md = 99
                        for rk in BITS[r_m]:
                            dk = dz[rk]
                            if dk < md:
                                md = dk
                        cost += md + rn
                    if cost < best_c:
                        best_c = cost
                        tgt = x
            mid_m -= BIT_VAL[tgt]
        else:
            bs = BITS[mid_m]
            dp = DIST[pos]
            tgt = bs[0]
            best_sc = 999
            for k in bs:
                sc = dp[k] * 4
                if k % 2:
                    sc -= 1
                iso = True
                ak_r = ADJ_MAT[k]
                for ak in bs:
                    if ak_r[ak]:
                        iso = False
                        break
                if iso:
                    sc -= 1
                if sc < best_sc:
                    best_sc = sc
                    tgt = k
            mid_m -= BIT_VAL[tgt]
        MFN[pos][tgt]()
        pos = tgt
        if get_pos_z() == -1:
            dig()
        dig()
        place(Sand)
        has_a = HAS_ADJ[tgt][mid_m]
        pd = PEEK_DIR[tgt]
        if pd != None:
            if get_ground_type(pd) == Sand:
                if not has_a:
                    place(Sand)
                else:
                    n2_m += BIT_VAL[tgt]
                s2_intact()
                return
            n2_m += BIT_VAL[tgt]
            TO_CEN[tgt]()
            repair_cen_l1()
            s2_repaired()
            return
        if not has_a:
            place(Sand)
            if get_pos_z() == -1:
                s2_intact()
                return
            n2_m += BIT_VAL[tgt]
            # corner, not adjacent to center (tgt % 2 == 0): stay in cen_state=2 -> repair immediately or continue?
            # Wait: in v07, cen_state==2 only repairs mid-loop when tgt%2==1! So for corner, let's check:
            # Since tgt is corner (even), remaining mid_m may be repaired later; or jump to s2_cen2!
            # Even cleaner: repair_cen_l1 only when mid_m==0 or edge; wait: let's add tiny s2_cen2 or just handle!
            s2_cen2()
            return
        n2_m += BIT_VAL[tgt]
    s3_cen0()


def finish_no_work_02():
    move(E)
    move(E)
    if cen_state == 2:
        z = get_pos_z()
        if z == -2:
            dig()
        elif z == -1:
            dig()
            dig()
        elif not z:
            dig()
            dig()
            dig()
        place(Sand)
        place(Sand)
        place(Sand)
    elif cen_state == 1:
        if get_entity_type() != Sunflower:
            place(Sand)
    else:
        if get_entity_type() != Sunflower:
            g = get_ground_type()
            if g == Sand:
                place(Sand)
            else:
                if g != Limestone:
                    while get_pos_z() != -3:
                        dig()
                place(Sand)
                place(Sand)
                place(Sand)
    harvest()

def finish_no_work_01():
    move(E)
    move(E)
    move(N)
    if cen_state == 2:
        z = get_pos_z()
        if z == -2:
            dig()
        elif z == -1:
            dig()
            dig()
        elif not z:
            dig()
            dig()
            dig()
        place(Sand)
        place(Sand)
        place(Sand)
    elif cen_state == 1:
        if get_entity_type() != Sunflower:
            place(Sand)
    else:
        if get_entity_type() != Sunflower:
            g = get_ground_type()
            if g == Sand:
                place(Sand)
            else:
                if g != Limestone:
                    while get_pos_z() != -3:
                        dig()
                place(Sand)
                place(Sand)
                place(Sand)
    harvest()

def stage2_from_02():
    global mid_m
    global n2_m
    global pos
    if not mid_m:
        if not n2_m:
            finish_no_work_02()
            return
    if cen_state:
        if cen_state == 1:
            pos = 9
            s2_intact()
            return
        move(E)
        move(E)
        repair_cen_l1()
        s2_repaired()
        return
    right_only = False
    if not NOT_RIGHT[mid_m]:
        if not NOT_RIGHT[n2_m]:
            right_only = True
    if not right_only:
        move(E)
        pos = 7
        if get_ground_type(E) == Sand:
            if mid_m >= 128:
                mid_m -= 128
                if get_pos_z() == -1:
                    dig()
                dig()
                place(Sand)
                if not HA7[mid_m]:
                    place(Sand)
                    if not mid_m:
                        if not n2_m:
                            if get_pos_z() == -3:
                                move(E)
                                harvest()
                                return
                            move(E)
                            if get_entity_type() != Sunflower:
                                place(Sand)
                            harvest()
                            return
                else:
                    n2_m += 128
            s2_intact()
            return
        if mid_m >= 128:
            mid_m -= 128
            if get_pos_z() == -1:
                dig()
            dig()
            place(Sand)
            n2_m += 128
        move(E)
        repair_cen_l1()
        s2_repaired()
        return
    move(W)
    move(W)
    pos = 3
    if get_ground_type(W) == Sand:
        if B3[mid_m]:
            mid_m -= 8
            if get_pos_z() == -1:
                dig()
            dig()
            place(Sand)
            has_a = False
            if mid_m:
                adj_r = ADJ_MAT[3]
                for ak in BITS[mid_m]:
                    if adj_r[ak]:
                        has_a = True
                        break
            if not has_a:
                place(Sand)
                if not mid_m:
                    if not n2_m:
                        if get_pos_z() == -3:
                            move(W)
                            harvest()
                            return
                        move(W)
                        if get_entity_type() != Sunflower:
                            place(Sand)
                        harvest()
                        return
            else:
                n2_m += 8
        s2_intact()
        return
    if B3[mid_m]:
        mid_m -= 8
        if get_pos_z() == -1:
            dig()
        dig()
        place(Sand)
        n2_m += 8
    move(W)
    repair_cen_l1()
    s2_repaired()

def stage2_from_01():
    global pos
    if not mid_m:
        if not n2_m:
            finish_no_work_01()
            return
    if not cen_state:
        pos = 10
        s2_cen0()
        return
    if cen_state == 1:
        pos = 10
        s2_intact()
        return
    if cen_state == 2:
        move(E)
        move(E)
        move(N)
        repair_cen_l1()
        s2_repaired()
        return
    pos = 10
    s2_cen0()

def finish_02_notsand():
    dig()
    place(Sand)
    if not mid_m:
        if not n2_m:
            if get_pos_z() == -3:
                move(E)
                move(E)
                harvest()
                return
    if get_ground_type(S) != Sand:
        move(S)
        dig()
        place(Sand)
        if not mid_m:
            if not n2_m:
                if get_pos_z() == -3:
                    move(E)
                    move(E)
                    move(N)
                    harvest()
                    return
                finish_no_work_01()
                return
        stage2_from_01()
        return
    stage2_from_02()

def finish_02_sand_p12():
    if pe:
        if get_ground_type(S) != Sand:
            move(S)
            dig()
            place(Sand)
            stage2_from_01()
            return
        stage2_from_02()
        return
    dig()
    place(Sand)
    if get_ground_type(S) != Sand:
        move(S)
        dig()
        place(Sand)
        stage2_from_01()
        return
    stage2_from_02()

def finish_02_sand_nop12():
    if pe:
        if get_ground_type(S) != Sand:
            move(S)
            dig()
            place(Sand)
            if not mid_m:
                if not n2_m:
                    if get_pos_z() == -3:
                        move(E)
                        move(E)
                        move(N)
                        harvest()
                        return
                    finish_no_work_01()
                    return
            stage2_from_01()
            return
        stage2_from_02()
        return
    if not mid_m:
        if not n2_m:
            dig()
            place(Sand)
            if get_pos_z() == -3:
                move(E)
                move(E)
                harvest()
                return
            if get_ground_type(S) != Sand:
                move(S)
                dig()
                place(Sand)
                if get_pos_z() == -3:
                    move(E)
                    move(E)
                    move(N)
                    harvest()
                    return
                finish_no_work_01()
                return
            finish_no_work_02()
            return
    if cen_state != 2:
        if mid_m % 8:
            if get_pos_z(S):
                move(S)
                dig()
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                stage2_from_01()
                return
        elif n2_m % 8:
            if get_pos_z(S):
                move(S)
                dig()
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                stage2_from_01()
                return
    dig()
    place(Sand)
    if get_ground_type(S) != Sand:
        move(S)
        dig()
        place(Sand)
        stage2_from_01()
        return
    stage2_from_02()

def c3_at02_dbl():
    if pe:
        if not mid_m:
            if not n2_m:
                if get_pos_z() == -3:
                    move(E)
                    move(E)
                    harvest()
                    return
    if get_ground_type() == Sand:
        finish_02_sand_nop12()
    else:
        finish_02_notsand()

def c3_at02_s():
    global mid_m
    if pe:
        if not mid_m:
            if not n2_m:
                if get_pos_z() == -3:
                    move(E)
                    move(E)
                    harvest()
                    return
    if get_ground_type(E) != Sand:
        mid_m += 128
        if get_ground_type() == Sand:
            finish_02_sand_p12()
        else:
            finish_02_notsand()
    else:
        if get_ground_type() == Sand:
            finish_02_sand_nop12()
        else:
            finish_02_notsand()

def c3_at02_s_f():
    global mid_m
    global cen_state
    if pe:
        if not mid_m:
            if not n2_m:
                if get_pos_z() == -3:
                    move(E)
                    move(E)
                    harvest()
                    return
    if get_ground_type(E) != Sand:
        mid_m += 128
        if get_ground_type() == Sand:
            cen_state = 2
            finish_02_sand_p12()
        else:
            finish_02_notsand()
    else:
        if get_ground_type() == Sand:
            cen_state = 2
            finish_02_sand_nop12()
        else:
            finish_02_notsand()

def c3_at02_n():
    global mid_m
    dig()
    if pe:
        if not mid_m:
            if not n2_m:
                if get_pos_z() == -3:
                    move(E)
                    move(E)
                    harvest()
                    return
    if get_ground_type(E) != Sand:
        mid_m += 128
        if get_ground_type() == Sand:
            finish_02_sand_p12()
        else:
            finish_02_notsand()
    else:
        if get_ground_type() == Sand:
            finish_02_sand_nop12()
        else:
            finish_02_notsand()

def c3_at02_n_f():
    global mid_m
    global cen_state
    dig()
    if pe:
        if not mid_m:
            if not n2_m:
                if get_pos_z() == -3:
                    move(E)
                    move(E)
                    harvest()
                    return
    if get_ground_type(E) != Sand:
        mid_m += 128
        if get_ground_type() == Sand:
            cen_state = 2
            finish_02_sand_p12()
        else:
            finish_02_notsand()
    else:
        if get_ground_type() == Sand:
            cen_state = 2
            finish_02_sand_nop12()
        else:
            finish_02_notsand()

def c3_mid_s():
    if not get_pos_z(S):
        dig()
        place(Sand)
        move(S)
        c3_at02_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(S)
        c3_at02_s()
    else:
        move(S)
        c3_at02_n()

def c3_mid_s_f():
    if not get_pos_z(S):
        dig()
        place(Sand)
        move(S)
        c3_at02_s_f()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(S)
        c3_at02_s_f()
    else:
        move(S)
        c3_at02_n_f()

def c3_mid_n():
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        move(S)
        c3_at02_s()
    else:
        move(S)
        c3_at02_n()

def c3_oc_s():
    move(W)
    if not get_pos_z(S):
        dig()
        place(Sand)
        move(S)
        c3_mid_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(S)
        c3_mid_s()
    else:
        move(S)
        c3_mid_n()

def c3_oc_n():
    move(W)
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        move(S)
        c3_mid_s()
    else:
        move(S)
        c3_mid_n()

def c3_cut():
    global mid_m
    global n2_m
    global cen_state
    if get_ground_type(W) == Sand:
        move(S)
        dig()
        place(Sand)
        if get_ground_type(W) == Sand:
            if get_ground_type(S) != Sand:
                n2_m += 64
                move(S)
                dig()
                place(Sand)
                if not cen_state:
                    if get_ground_type(E) == Sand:
                        cen_state = 1
                    else:
                        cen_state = 2
                if cen_state == 1:
                    if get_ground_type(W) == Sand:
                        if get_ground_type(S) == Sand:
                            place(Sand)
                            if get_pos_z() != -1:
                                n2_m += 128
                        else:
                            n2_m += 128
                    else:
                        n2_m += 128
                else:
                    n2_m += 128
                move(W)
                c3_at02_dbl()
            else:
                if cen_state != 2:
                    if get_ground_type(E) == Sand:
                        place(Sand)
                        if get_pos_z() == -1:
                            cen_state = 1
                            move(W)
                            c3_mid_s()
                        else:
                            n2_m += 64
                            move(W)
                            if not cen_state:
                                c3_mid_s_f()
                            else:
                                c3_mid_s()
                    else:
                        n2_m += 64
                        move(W)
                        c3_mid_s()
                else:
                    n2_m += 64
                    move(W)
                    c3_mid_s()
        else:
            n2_m += 64
            move(W)
            c3_mid_s()
    else:
        mid_m += 64
        c3_oc_s()

def c3_entry_s():
    move(W)
    if get_ground_type(S) != Sand:
        dig()
        place(Sand)
        c3_cut()
    elif not get_pos_z(W):
        dig()
        place(Sand)
        c3_oc_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        c3_oc_s()
    else:
        c3_oc_n()

def c3_entry_n():
    move(W)
    dig()
    if get_ground_type(S) != Sand:
        dig()
        place(Sand)
        c3_cut()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        c3_oc_s()
    else:
        c3_oc_n()

def c2_end_dbl():
    if not get_pos_z(W):
        dig()
        place(Sand)
        c3_entry_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        c3_entry_s()
    else:
        c3_entry_n()

def c2_end_s():
    global mid_m
    if not get_pos_z(W):
        dig()
        place(Sand)
        mid_m += M32[get_ground_type(S)]
        c3_entry_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M32[get_ground_type(S)]
        c3_entry_s()
    else:
        mid_m += M32[get_ground_type(S)]
        c3_entry_n()

def c2_end_s_f():
    global mid_m
    global cen_state
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M32[get_ground_type(S)]
        c3_entry_s()
    else:
        cen_state = 2
        if not get_pos_z(W):
            dig()
            place(Sand)
            if get_ground_type(S) != Sand:
                mid_m += 32
            c3_entry_s()
        else:
            if get_ground_type(S) != Sand:
                mid_m += 32
            c3_entry_n()

def c2_end_n():
    global mid_m
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M32[get_ground_type(S)]
        c3_entry_s()
    else:
        mid_m += M32[get_ground_type(S)]
        c3_entry_n()

def c2_end_n_f():
    global mid_m
    global cen_state
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M32[get_ground_type(S)]
        c3_entry_s()
    else:
        cen_state = 2
        mid_m += M32[get_ground_type(S)]
        c3_entry_n()

def c2_mid_s():
    if not get_pos_z(W):
        dig()
        place(Sand)
        move(W)
        c2_end_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(W)
        c2_end_s()
    else:
        move(W)
        c2_end_n()

def c2_mid_s_f():
    if not get_pos_z(W):
        dig()
        place(Sand)
        move(W)
        c2_end_s_f()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(W)
        c2_end_s_f()
    else:
        move(W)
        c2_end_n_f()

def c2_mid_n():
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        move(W)
        c2_end_s()
    else:
        move(W)
        c2_end_n()

def c2_oc_s():
    move(N)
    if not get_pos_z(W):
        dig()
        place(Sand)
        move(W)
        c2_mid_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(W)
        c2_mid_s()
    else:
        move(W)
        c2_mid_n()

def c2_oc_n():
    move(N)
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        move(W)
        c2_mid_s()
    else:
        move(W)
        c2_mid_n()

def c2_cut():
    global mid_m
    global n2_m
    global cen_state
    if get_ground_type(N) == Sand:
        move(W)
        dig()
        place(Sand)
        if get_ground_type(N) == Sand:
            if get_ground_type(W) != Sand:
                n2_m += 16
                move(W)
                dig()
                place(Sand)
                if not cen_state:
                    if get_ground_type(S) == Sand:
                        cen_state = 1
                    else:
                        cen_state = 2
                if cen_state == 1:
                    if get_ground_type(N) == Sand:
                        if get_ground_type(W) == Sand:
                            place(Sand)
                            if get_pos_z() != -1:
                                n2_m += 32
                        else:
                            n2_m += 32
                    else:
                        n2_m += 32
                else:
                    n2_m += 32
                move(N)
                c2_end_dbl()
            else:
                if cen_state != 2:
                    if get_ground_type(S) == Sand:
                        place(Sand)
                        if get_pos_z() == -1:
                            cen_state = 1
                            move(N)
                            c2_mid_s()
                        else:
                            n2_m += 16
                            move(N)
                            if not cen_state:
                                c2_mid_s_f()
                            else:
                                c2_mid_s()
                    else:
                        n2_m += 16
                        move(N)
                        c2_mid_s()
                else:
                    n2_m += 16
                    move(N)
                    c2_mid_s()
        else:
            n2_m += 16
            move(N)
            c2_mid_s()
    else:
        mid_m += 16
        c2_oc_s()

def c2_entry_s():
    move(N)
    if get_ground_type(W) != Sand:
        dig()
        place(Sand)
        c2_cut()
    elif not get_pos_z(N):
        dig()
        place(Sand)
        c2_oc_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        c2_oc_s()
    else:
        c2_oc_n()

def c2_entry_n():
    move(N)
    dig()
    if get_ground_type(W) != Sand:
        dig()
        place(Sand)
        c2_cut()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        c2_oc_s()
    else:
        c2_oc_n()

def c1_end_dbl():
    if not get_pos_z(N):
        dig()
        place(Sand)
        c2_entry_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        c2_entry_s()
    else:
        c2_entry_n()

def c1_end_s():
    global mid_m
    if not get_pos_z(N):
        dig()
        place(Sand)
        mid_m += M8[get_ground_type(W)]
        c2_entry_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M8[get_ground_type(W)]
        c2_entry_s()
    else:
        mid_m += M8[get_ground_type(W)]
        c2_entry_n()

def c1_end_s_f():
    global mid_m
    global cen_state
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M8[get_ground_type(W)]
        c2_entry_s()
    else:
        cen_state = 2
        if not get_pos_z(N):
            dig()
            place(Sand)
            if get_ground_type(W) != Sand:
                mid_m += 8
            c2_entry_s()
        else:
            if get_ground_type(W) != Sand:
                mid_m += 8
            c2_entry_n()

def c1_end_n():
    global mid_m
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M8[get_ground_type(W)]
        c2_entry_s()
    else:
        mid_m += M8[get_ground_type(W)]
        c2_entry_n()

def c1_end_n_f():
    global mid_m
    global cen_state
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M8[get_ground_type(W)]
        c2_entry_s()
    else:
        cen_state = 2
        mid_m += M8[get_ground_type(W)]
        c2_entry_n()

def c1_mid_s():
    if not get_pos_z(N):
        dig()
        place(Sand)
        move(N)
        c1_end_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(N)
        c1_end_s()
    else:
        move(N)
        c1_end_n()

def c1_mid_s_f():
    if not get_pos_z(N):
        dig()
        place(Sand)
        move(N)
        c1_end_s_f()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(N)
        c1_end_s_f()
    else:
        move(N)
        c1_end_n_f()

def c1_mid_n():
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        move(N)
        c1_end_s()
    else:
        move(N)
        c1_end_n()

def c1_oc_s():
    move(E)
    if not get_pos_z(N):
        dig()
        place(Sand)
        move(N)
        c1_mid_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(N)
        c1_mid_s()
    else:
        move(N)
        c1_mid_n()

def c1_oc_n():
    move(E)
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        move(N)
        c1_mid_s()
    else:
        move(N)
        c1_mid_n()

def c1_cut():
    global mid_m
    global n2_m
    global cen_state
    if get_ground_type(E) == Sand:
        move(N)
        dig()
        place(Sand)
        if get_ground_type(E) == Sand:
            if get_ground_type(N) != Sand:
                n2_m += 4
                move(N)
                dig()
                place(Sand)
                if get_ground_type(W) == Sand:
                    cen_state = 1
                    if get_ground_type(E) == Sand:
                        if get_ground_type(N) == Sand:
                            place(Sand)
                            if get_pos_z() != -1:
                                n2_m += 8
                        else:
                            n2_m += 8
                    else:
                        n2_m += 8
                else:
                    cen_state = 2
                    n2_m += 8
                move(E)
                c1_end_dbl()
            else:
                if get_ground_type(W) == Sand:
                    place(Sand)
                    if get_pos_z() == -1:
                        cen_state = 1
                        move(E)
                        c1_mid_s()
                    else:
                        n2_m += 4
                        move(E)
                        c1_mid_s_f()
                else:
                    n2_m += 4
                    move(E)
                    c1_mid_s()
        else:
            n2_m += 4
            move(E)
            c1_mid_s()
    else:
        mid_m += 4
        c1_oc_s()

def c1_entry_s():
    move(E)
    if get_ground_type(N) != Sand:
        dig()
        place(Sand)
        c1_cut()
    elif not get_pos_z(E):
        dig()
        place(Sand)
        c1_oc_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        c1_oc_s()
    else:
        c1_oc_n()

def c1_entry_n():
    move(E)
    dig()
    if get_ground_type(N) != Sand:
        dig()
        place(Sand)
        c1_cut()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        c1_oc_s()
    else:
        c1_oc_n()

def s20_s():
    global mid_m
    move(E)
    if not get_pos_z(E):
        dig()
        place(Sand)
        mid_m += M2[get_ground_type(N)]
        c1_entry_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M2[get_ground_type(N)]
        c1_entry_s()
    else:
        mid_m += M2[get_ground_type(N)]
        c1_entry_n()

def s20_n():
    global mid_m
    move(E)
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M2[get_ground_type(N)]
        c1_entry_s()
    else:
        mid_m += M2[get_ground_type(N)]
        c1_entry_n()

def s10_s():
    global mid_m
    move(E)
    if not get_pos_z(E):
        dig()
        place(Sand)
        mid_m = M1[get_ground_type(N)]
        s20_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m = M1[get_ground_type(N)]
        s20_s()
    else:
        mid_m = M1[get_ground_type(N)]
        s20_n()

def s10_n():
    global mid_m
    move(E)
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m = M1[get_ground_type(N)]
        s20_s()
    else:
        mid_m = M1[get_ground_type(N)]
        s20_n()


def cw_finish_no_work_02():
    move(N)
    move(N)
    if cen_state == 2:
        z = get_pos_z()
        if z == -2:
            dig()
        elif z == -1:
            dig()
            dig()
        elif not z:
            dig()
            dig()
            dig()
        place(Sand)
        place(Sand)
        place(Sand)
    elif cen_state == 1:
        if get_entity_type() != Sunflower:
            place(Sand)
    else:
        if get_entity_type() != Sunflower:
            g = get_ground_type()
            if g == Sand:
                place(Sand)
            else:
                if g != Limestone:
                    while get_pos_z() != -3:
                        dig()
                place(Sand)
                place(Sand)
                place(Sand)
    harvest()

def cw_finish_no_work_01():
    move(N)
    move(N)
    move(E)
    if cen_state == 2:
        z = get_pos_z()
        if z == -2:
            dig()
        elif z == -1:
            dig()
            dig()
        elif not z:
            dig()
            dig()
            dig()
        place(Sand)
        place(Sand)
        place(Sand)
    elif cen_state == 1:
        if get_entity_type() != Sunflower:
            place(Sand)
    else:
        if get_entity_type() != Sunflower:
            g = get_ground_type()
            if g == Sand:
                place(Sand)
            else:
                if g != Limestone:
                    while get_pos_z() != -3:
                        dig()
                place(Sand)
                place(Sand)
                place(Sand)
    harvest()

def cw_finish_02_notsand():
    dig()
    place(Sand)
    if not mid_m:
        if not n2_m:
            if get_pos_z() == -3:
                move(N)
                move(N)
                harvest()
                return
    if get_ground_type(W) != Sand:
        move(W)
        dig()
        place(Sand)
        if not mid_m:
            if not n2_m:
                if get_pos_z() == -3:
                    move(N)
                    move(N)
                    move(E)
                    harvest()
                    return
                cw_finish_no_work_01()
                return
        cw_stage2_from_01()
        return
    cw_stage2_from_02()

def cw_finish_02_sand_p12():
    if pe:
        if get_ground_type(W) != Sand:
            move(W)
            dig()
            place(Sand)
            cw_stage2_from_01()
            return
        cw_stage2_from_02()
        return
    dig()
    place(Sand)
    if get_ground_type(W) != Sand:
        move(W)
        dig()
        place(Sand)
        cw_stage2_from_01()
        return
    cw_stage2_from_02()

def cw_finish_02_sand_nop12():
    if pe:
        if get_ground_type(W) != Sand:
            move(W)
            dig()
            place(Sand)
            if not mid_m:
                if not n2_m:
                    if get_pos_z() == -3:
                        move(N)
                        move(N)
                        move(E)
                        harvest()
                        return
                    cw_finish_no_work_01()
                    return
            cw_stage2_from_01()
            return
        cw_stage2_from_02()
        return
    if not mid_m:
        if not n2_m:
            dig()
            place(Sand)
            if get_pos_z() == -3:
                move(N)
                move(N)
                harvest()
                return
            if get_ground_type(W) != Sand:
                move(W)
                dig()
                place(Sand)
                if get_pos_z() == -3:
                    move(N)
                    move(N)
                    move(E)
                    harvest()
                    return
                cw_finish_no_work_01()
                return
            cw_finish_no_work_02()
            return
    if cen_state != 2:
        if HAS_LEFT[mid_m]:
            if get_pos_z(W):
                move(W)
                dig()
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                cw_stage2_from_01()
                return
        elif HAS_LEFT[n2_m]:
            if get_pos_z(W):
                move(W)
                dig()
                if get_ground_type() != Sand:
                    dig()
                    place(Sand)
                cw_stage2_from_01()
                return
    dig()
    place(Sand)
    if get_ground_type(W) != Sand:
        move(W)
        dig()
        place(Sand)
        cw_stage2_from_01()
        return
    cw_stage2_from_02()

def cw_c3_at02_dbl():
    if pe:
        if not mid_m:
            if not n2_m:
                if get_pos_z() == -3:
                    move(N)
                    move(N)
                    harvest()
                    return
    if get_ground_type() == Sand:
        cw_finish_02_sand_nop12()
    else:
        cw_finish_02_notsand()

def cw_c3_at02_s():
    global mid_m
    if pe:
        if not mid_m:
            if not n2_m:
                if get_pos_z() == -3:
                    move(N)
                    move(N)
                    harvest()
                    return
    if get_ground_type(N) != Sand:
        mid_m += 2
        if get_ground_type() == Sand:
            cw_finish_02_sand_p12()
        else:
            cw_finish_02_notsand()
    else:
        if get_ground_type() == Sand:
            cw_finish_02_sand_nop12()
        else:
            cw_finish_02_notsand()

def cw_c3_at02_s_f():
    global mid_m
    global cen_state
    if pe:
        if not mid_m:
            if not n2_m:
                if get_pos_z() == -3:
                    move(N)
                    move(N)
                    harvest()
                    return
    if get_ground_type(N) != Sand:
        mid_m += 2
        if get_ground_type() == Sand:
            cen_state = 2
            cw_finish_02_sand_p12()
        else:
            cw_finish_02_notsand()
    else:
        if get_ground_type() == Sand:
            cen_state = 2
            cw_finish_02_sand_nop12()
        else:
            cw_finish_02_notsand()

def cw_c3_at02_n():
    global mid_m
    dig()
    if pe:
        if not mid_m:
            if not n2_m:
                if get_pos_z() == -3:
                    move(N)
                    move(N)
                    harvest()
                    return
    if get_ground_type(N) != Sand:
        mid_m += 2
        if get_ground_type() == Sand:
            cw_finish_02_sand_p12()
        else:
            cw_finish_02_notsand()
    else:
        if get_ground_type() == Sand:
            cw_finish_02_sand_nop12()
        else:
            cw_finish_02_notsand()

def cw_c3_at02_n_f():
    global mid_m
    global cen_state
    dig()
    if pe:
        if not mid_m:
            if not n2_m:
                if get_pos_z() == -3:
                    move(N)
                    move(N)
                    harvest()
                    return
    if get_ground_type(N) != Sand:
        mid_m += 2
        if get_ground_type() == Sand:
            cen_state = 2
            cw_finish_02_sand_p12()
        else:
            cw_finish_02_notsand()
    else:
        if get_ground_type() == Sand:
            cen_state = 2
            cw_finish_02_sand_nop12()
        else:
            cw_finish_02_notsand()

def cw_c3_mid_s():
    if not get_pos_z(W):
        dig()
        place(Sand)
        move(W)
        cw_c3_at02_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(W)
        cw_c3_at02_s()
    else:
        move(W)
        cw_c3_at02_n()

def cw_c3_mid_s_f():
    if not get_pos_z(W):
        dig()
        place(Sand)
        move(W)
        cw_c3_at02_s_f()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(W)
        cw_c3_at02_s_f()
    else:
        move(W)
        cw_c3_at02_n_f()

def cw_c3_mid_n():
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        move(W)
        cw_c3_at02_s()
    else:
        move(W)
        cw_c3_at02_n()

def cw_c3_oc_s():
    move(S)
    if not get_pos_z(W):
        dig()
        place(Sand)
        move(W)
        cw_c3_mid_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(W)
        cw_c3_mid_s()
    else:
        move(W)
        cw_c3_mid_n()

def cw_c3_oc_n():
    move(S)
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        move(W)
        cw_c3_mid_s()
    else:
        move(W)
        cw_c3_mid_n()

def cw_c3_cut():
    global mid_m
    global n2_m
    global cen_state
    if get_ground_type(S) == Sand:
        move(W)
        dig()
        place(Sand)
        if get_ground_type(S) == Sand:
            if get_ground_type(W) != Sand:
                n2_m += 4
                move(W)
                dig()
                place(Sand)
                if not cen_state:
                    if get_ground_type(N) == Sand:
                        cen_state = 1
                    else:
                        cen_state = 2
                if cen_state == 1:
                    if get_ground_type(S) == Sand:
                        if get_ground_type(W) == Sand:
                            place(Sand)
                            if get_pos_z() != -1:
                                n2_m += 2
                        else:
                            n2_m += 2
                    else:
                        n2_m += 2
                else:
                    n2_m += 2
                move(S)
                cw_c3_at02_dbl()
            else:
                if cen_state != 2:
                    if get_ground_type(N) == Sand:
                        place(Sand)
                        if get_pos_z() == -1:
                            cen_state = 1
                            move(S)
                            cw_c3_mid_s()
                        else:
                            n2_m += 4
                            move(S)
                            if not cen_state:
                                cw_c3_mid_s_f()
                            else:
                                cw_c3_mid_s()
                    else:
                        n2_m += 4
                        move(S)
                        cw_c3_mid_s()
                else:
                    n2_m += 4
                    move(S)
                    cw_c3_mid_s()
        else:
            n2_m += 4
            move(S)
            cw_c3_mid_s()
    else:
        mid_m += 4
        cw_c3_oc_s()

def cw_c3_entry_s():
    move(S)
    if get_ground_type(W) != Sand:
        dig()
        place(Sand)
        cw_c3_cut()
    elif not get_pos_z(S):
        dig()
        place(Sand)
        cw_c3_oc_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        cw_c3_oc_s()
    else:
        cw_c3_oc_n()

def cw_c3_entry_n():
    move(S)
    dig()
    if get_ground_type(W) != Sand:
        dig()
        place(Sand)
        cw_c3_cut()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        cw_c3_oc_s()
    else:
        cw_c3_oc_n()

def cw_c2_end_dbl():
    if not get_pos_z(S):
        dig()
        place(Sand)
        cw_c3_entry_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        cw_c3_entry_s()
    else:
        cw_c3_entry_n()

def cw_c2_end_s():
    global mid_m
    if not get_pos_z(S):
        dig()
        place(Sand)
        mid_m += M8[get_ground_type(W)]
        cw_c3_entry_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M8[get_ground_type(W)]
        cw_c3_entry_s()
    else:
        mid_m += M8[get_ground_type(W)]
        cw_c3_entry_n()

def cw_c2_end_s_f():
    global mid_m
    global cen_state
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M8[get_ground_type(W)]
        cw_c3_entry_s()
    else:
        cen_state = 2
        if not get_pos_z(S):
            dig()
            place(Sand)
            if get_ground_type(W) != Sand:
                mid_m += 8
            cw_c3_entry_s()
        else:
            if get_ground_type(W) != Sand:
                mid_m += 8
            cw_c3_entry_n()

def cw_c2_end_n():
    global mid_m
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M8[get_ground_type(W)]
        cw_c3_entry_s()
    else:
        mid_m += M8[get_ground_type(W)]
        cw_c3_entry_n()

def cw_c2_end_n_f():
    global mid_m
    global cen_state
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M8[get_ground_type(W)]
        cw_c3_entry_s()
    else:
        cen_state = 2
        mid_m += M8[get_ground_type(W)]
        cw_c3_entry_n()

def cw_c2_mid_s():
    if not get_pos_z(S):
        dig()
        place(Sand)
        move(S)
        cw_c2_end_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(S)
        cw_c2_end_s()
    else:
        move(S)
        cw_c2_end_n()

def cw_c2_mid_s_f():
    if not get_pos_z(S):
        dig()
        place(Sand)
        move(S)
        cw_c2_end_s_f()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(S)
        cw_c2_end_s_f()
    else:
        move(S)
        cw_c2_end_n_f()

def cw_c2_mid_n():
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        move(S)
        cw_c2_end_s()
    else:
        move(S)
        cw_c2_end_n()

def cw_c2_oc_s():
    move(E)
    if not get_pos_z(S):
        dig()
        place(Sand)
        move(S)
        cw_c2_mid_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(S)
        cw_c2_mid_s()
    else:
        move(S)
        cw_c2_mid_n()

def cw_c2_oc_n():
    move(E)
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        move(S)
        cw_c2_mid_s()
    else:
        move(S)
        cw_c2_mid_n()

def cw_c2_cut():
    global mid_m
    global n2_m
    global cen_state
    if get_ground_type(E) == Sand:
        move(S)
        dig()
        place(Sand)
        if get_ground_type(E) == Sand:
            if get_ground_type(S) != Sand:
                n2_m += 16
                move(S)
                dig()
                place(Sand)
                if not cen_state:
                    if get_ground_type(W) == Sand:
                        cen_state = 1
                    else:
                        cen_state = 2
                if cen_state == 1:
                    if get_ground_type(E) == Sand:
                        if get_ground_type(S) == Sand:
                            place(Sand)
                            if get_pos_z() != -1:
                                n2_m += 8
                        else:
                            n2_m += 8
                    else:
                        n2_m += 8
                else:
                    n2_m += 8
                move(E)
                cw_c2_end_dbl()
            else:
                if cen_state != 2:
                    if get_ground_type(W) == Sand:
                        place(Sand)
                        if get_pos_z() == -1:
                            cen_state = 1
                            move(E)
                            cw_c2_mid_s()
                        else:
                            n2_m += 16
                            move(E)
                            if not cen_state:
                                cw_c2_mid_s_f()
                            else:
                                cw_c2_mid_s()
                    else:
                        n2_m += 16
                        move(E)
                        cw_c2_mid_s()
                else:
                    n2_m += 16
                    move(E)
                    cw_c2_mid_s()
        else:
            n2_m += 16
            move(E)
            cw_c2_mid_s()
    else:
        mid_m += 16
        cw_c2_oc_s()

def cw_c2_entry_s():
    move(E)
    if get_ground_type(S) != Sand:
        dig()
        place(Sand)
        cw_c2_cut()
    elif not get_pos_z(E):
        dig()
        place(Sand)
        cw_c2_oc_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        cw_c2_oc_s()
    else:
        cw_c2_oc_n()

def cw_c2_entry_n():
    move(E)
    dig()
    if get_ground_type(S) != Sand:
        dig()
        place(Sand)
        cw_c2_cut()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        cw_c2_oc_s()
    else:
        cw_c2_oc_n()

def cw_c1_end_dbl():
    if not get_pos_z(E):
        dig()
        place(Sand)
        cw_c2_entry_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        cw_c2_entry_s()
    else:
        cw_c2_entry_n()

def cw_c1_end_s():
    global mid_m
    if not get_pos_z(E):
        dig()
        place(Sand)
        mid_m += M32[get_ground_type(S)]
        cw_c2_entry_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M32[get_ground_type(S)]
        cw_c2_entry_s()
    else:
        mid_m += M32[get_ground_type(S)]
        cw_c2_entry_n()

def cw_c1_end_s_f():
    global mid_m
    global cen_state
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M32[get_ground_type(S)]
        cw_c2_entry_s()
    else:
        cen_state = 2
        if not get_pos_z(E):
            dig()
            place(Sand)
            if get_ground_type(S) != Sand:
                mid_m += 32
            cw_c2_entry_s()
        else:
            if get_ground_type(S) != Sand:
                mid_m += 32
            cw_c2_entry_n()

def cw_c1_end_n():
    global mid_m
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M32[get_ground_type(S)]
        cw_c2_entry_s()
    else:
        mid_m += M32[get_ground_type(S)]
        cw_c2_entry_n()

def cw_c1_end_n_f():
    global mid_m
    global cen_state
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M32[get_ground_type(S)]
        cw_c2_entry_s()
    else:
        cen_state = 2
        mid_m += M32[get_ground_type(S)]
        cw_c2_entry_n()

def cw_c1_mid_s():
    if not get_pos_z(E):
        dig()
        place(Sand)
        move(E)
        cw_c1_end_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(E)
        cw_c1_end_s()
    else:
        move(E)
        cw_c1_end_n()

def cw_c1_mid_s_f():
    if not get_pos_z(E):
        dig()
        place(Sand)
        move(E)
        cw_c1_end_s_f()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(E)
        cw_c1_end_s_f()
    else:
        move(E)
        cw_c1_end_n_f()

def cw_c1_mid_n():
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        move(E)
        cw_c1_end_s()
    else:
        move(E)
        cw_c1_end_n()

def cw_c1_oc_s():
    move(N)
    if not get_pos_z(E):
        dig()
        place(Sand)
        move(E)
        cw_c1_mid_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        move(E)
        cw_c1_mid_s()
    else:
        move(E)
        cw_c1_mid_n()

def cw_c1_oc_n():
    move(N)
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        move(E)
        cw_c1_mid_s()
    else:
        move(E)
        cw_c1_mid_n()

def cw_c1_cut():
    global mid_m
    global n2_m
    global cen_state
    if get_ground_type(N) == Sand:
        move(E)
        dig()
        place(Sand)
        if get_ground_type(N) == Sand:
            if get_ground_type(E) != Sand:
                n2_m += 64
                move(E)
                dig()
                place(Sand)
                if get_ground_type(S) == Sand:
                    cen_state = 1
                    if get_ground_type(N) == Sand:
                        if get_ground_type(E) == Sand:
                            place(Sand)
                            if get_pos_z() != -1:
                                n2_m += 32
                        else:
                            n2_m += 32
                    else:
                        n2_m += 32
                else:
                    cen_state = 2
                    n2_m += 32
                move(N)
                cw_c1_end_dbl()
            else:
                if get_ground_type(S) == Sand:
                    place(Sand)
                    if get_pos_z() == -1:
                        cen_state = 1
                        move(N)
                        cw_c1_mid_s()
                    else:
                        n2_m += 64
                        move(N)
                        cw_c1_mid_s_f()
                else:
                    n2_m += 64
                    move(N)
                    cw_c1_mid_s()
        else:
            n2_m += 64
            move(N)
            cw_c1_mid_s()
    else:
        mid_m += 64
        cw_c1_oc_s()

def cw_c1_entry_s():
    move(N)
    if get_ground_type(E) != Sand:
        dig()
        place(Sand)
        cw_c1_cut()
    elif not get_pos_z(N):
        dig()
        place(Sand)
        cw_c1_oc_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        cw_c1_oc_s()
    else:
        cw_c1_oc_n()

def cw_c1_entry_n():
    move(N)
    dig()
    if get_ground_type(E) != Sand:
        dig()
        place(Sand)
        cw_c1_cut()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        cw_c1_oc_s()
    else:
        cw_c1_oc_n()

def cw_s20_s():
    global mid_m
    move(N)
    if not get_pos_z(N):
        dig()
        place(Sand)
        mid_m += M128[get_ground_type(E)]
        cw_c1_entry_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M128[get_ground_type(E)]
        cw_c1_entry_s()
    else:
        mid_m += M128[get_ground_type(E)]
        cw_c1_entry_n()

def cw_s20_n():
    global mid_m
    move(N)
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m += M128[get_ground_type(E)]
        cw_c1_entry_s()
    else:
        mid_m += M128[get_ground_type(E)]
        cw_c1_entry_n()

def cw_s10_s():
    global mid_m
    move(N)
    if not get_pos_z(N):
        dig()
        place(Sand)
        mid_m = M1[get_ground_type(E)]
        cw_s20_s()
    elif get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m = M1[get_ground_type(E)]
        cw_s20_s()
    else:
        mid_m = M1[get_ground_type(E)]
        cw_s20_n()

def cw_s10_n():
    global mid_m
    move(N)
    dig()
    if get_ground_type() != Sand:
        dig()
        place(Sand)
        mid_m = M1[get_ground_type(E)]
        cw_s20_s()
    else:
        mid_m = M1[get_ground_type(E)]
        cw_s20_n()

def cw_stage2_from_02():
    global mid_m
    global n2_m
    global pos
    if not mid_m:
        if not n2_m:
            cw_finish_no_work_02()
            return
    if cen_state:
        if cen_state == 1:
            pos = 11
            s2_intact()
            return
        move(N)
        move(N)
        repair_cen_l1()
        s2_repaired()
        return
    top_only = False
    if not NOT_TOP[mid_m]:
        if not NOT_TOP[n2_m]:
            top_only = True
    if not top_only:
        move(N)
        pos = 1
        if get_ground_type(N) == Sand:
            if B1[mid_m]:
                mid_m -= 2
                if get_pos_z() == -1:
                    dig()
                dig()
                place(Sand)
                if not HA1[mid_m]:
                    place(Sand)
                    if not mid_m:
                        if not n2_m:
                            if get_pos_z() == -3:
                                move(N)
                                harvest()
                                return
                            move(N)
                            if get_entity_type() != Sunflower:
                                place(Sand)
                            harvest()
                            return
                else:
                    n2_m += 2
            s2_intact()
            return
        if B1[mid_m]:
            mid_m -= 2
            if get_pos_z() == -1:
                dig()
            dig()
            place(Sand)
            n2_m += 2
        move(N)
        repair_cen_l1()
        s2_repaired()
        return
    move(S)
    move(S)
    pos = 5
    if get_ground_type(S) == Sand:
        if B5[mid_m]:
            mid_m -= 32
            if get_pos_z() == -1:
                dig()
            dig()
            place(Sand)
            has_a = False
            if mid_m:
                adj_r = ADJ_MAT[5]
                for ak in BITS[mid_m]:
                    if adj_r[ak]:
                        has_a = True
                        break
            if not has_a:
                place(Sand)
                if not mid_m:
                    if not n2_m:
                        if get_pos_z() == -3:
                            move(S)
                            harvest()
                            return
                        move(S)
                        if get_entity_type() != Sunflower:
                            place(Sand)
                        harvest()
                        return
            else:
                n2_m += 32
        s2_intact()
        return
    if B5[mid_m]:
        mid_m -= 32
        if get_pos_z() == -1:
            dig()
        dig()
        place(Sand)
        n2_m += 32
    move(S)
    repair_cen_l1()
    s2_repaired()

def cw_stage2_from_01():
    global pos
    if not mid_m:
        if not n2_m:
            cw_finish_no_work_01()
            return
    if not cen_state:
        pos = 12
        s2_cen0()
        return
    if cen_state == 1:
        pos = 12
        s2_intact()
        return
    if cen_state == 2:
        move(N)
        move(N)
        move(E)
        repair_cen_l1()
        s2_repaired()
        return
    pos = 12
    s2_cen0()


def _one_tower():
    global mid_m
    global n2_m
    global cen_state
    global pe
    clear()
    g0 = get_ground_type()
    gE = get_ground_type(E)
    gN = get_ground_type(N)
    while {g0, gE, gN, get_ground_type(W), get_ground_type(S)} == RSET:
        clear()
        g0 = get_ground_type()
        gE = get_ground_type(E)
        gN = get_ground_type(N)

    mid_m = 0
    n2_m = 0
    cen_state = 0

    if g0 != Rock:
        dig()
        dig()
        if get_ground_type() != Sand:
            dig()
            place(Sand)
            pe = True
            s10_s()
        elif gN == Rock:
            if gE != Rock:
                pe = False
                cw_s10_n()
            else:
                pe = False
                s10_n()
        else:
            pe = False
            s10_n()
    elif gE != Rock:
        move(E)
        dig()
        dig()
        mid_m = M1[get_ground_type(N)]
        dig()
        place(Sand)
        if get_ground_type(W) != Sand:
            move(W)
            dig()
            place(Sand)
            move(E)
            pe = True
            s20_s()
        else:
            pe = False
            s20_s()
    elif gN != Rock:
        move(N)
        dig()
        dig()
        mid_m = M1[get_ground_type(E)]
        dig()
        place(Sand)
        if get_ground_type(S) != Sand:
            move(S)
            dig()
            place(Sand)
            move(N)
            pe = True
            cw_s20_s()
        else:
            pe = False
            cw_s20_s()
    else:
        dig()
        dig()
        if get_ground_type() != Sand:
            dig()
            place(Sand)
            pe = True
            s10_s()
        else:
            pe = False
            s10_n()

def lb_pyramids_single():
    set_world_size(5)
    for _ in range(300):
        _one_tower()
    while num_items(Power) < 30000:
        _one_tower()


if __name__ == "__main__":
    lb_pyramids_single()
