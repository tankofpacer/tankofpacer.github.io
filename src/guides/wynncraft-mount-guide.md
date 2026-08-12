---
title: "Wynncraft 坐骑指南"
game_version: "2.2.0"
updated: "2026-08-10"
category: "mounts"
---

::: info
**注意：** 本页面仍在建设中，部分内容可能不完整。

**信息来源**：本文内容翻译自 Wynncraft Wiki —— [Mounts](https://wynncraft.wiki.gg/wiki/Mounts)。另有[个人攻略](/guides/wynncraft-mount-strategy.html)页面，是按照经验总结出的一些心得。
:::

**坐骑系统（Mounts）** 是在 **2.2.0**「Fruma Expansion」版本中引入的。

## 坐骑类型与围栏（Mount Types & Enclosures）

当前共有三种坐骑：**Horse**（马）、**Wyvern**（飞龙）和 **Adasaur**（跃羽龙）。每种坐骑都可以从特定的 Mount Merchant 处购买，价格为 **24 Emerald Blocks**。不过，在购买后必须先将其放入对应的 **Mount Enclosure** 中才能骑乘。Wynncraft 世界中分布着三座 Enclosure，每座附近都配备有 Mount Merchant、Bank 和 Scroll Merchant，方便玩家使用。

要将坐骑安置到 Enclosure 中，请与 **Feeder** 交互（**右键点击**），打开主界面。随后，可以将坐骑鞍具从背包拖拽到界面左侧的槽位中。玩家初始拥有 **3 个槽位**，在达到 **HERO+** 和 **CHAMPION** 等级时各额外解锁 1 个。每种坐骑只能放入对应的 Enclosure，例如：Horse 必须在 **Ternaves Ranch**（位于 Wynn 大陆）购买和存放。

将坐骑鞍具放入 Enclosure 后，玩家可以**左键点击**它，获得一个召唤坐骑的道具。该道具可以在任意地点**右键使用**以召唤并开始骑乘。若召唤道具被丢弃则会消失，但可以在对应 Enclosure 中免费重新领取。同一种坐骑可以创建多个召唤道具，分发到多个角色使用。只要至少有一个角色满足该坐骑的 **Combat Level** 和 **Quest** 要求，任何角色都可以使用该坐骑。

| Mount Type | Items | Enclosure | Requirements | Characteristics |
|---|---|---|---|---|
| **Horse** | **Saddle**（鞍具）<br>**Whistle**（哨笛） | **Ternaves Ranch**, Wynn | Combat Level 9<br>完成 Quest「Stable Story」 | 最高极速，操控性良好<br>加速较慢 |
| **Wyvern** | **Reins**（缰绳）<br>**Flute**（长笛） | **Bantisu Quarters**, Gavel | Combat Level 84<br>完成 Quest「The Canyon Guides」 | 可飞行，有最大高度限制<br>速度和加速较慢 |
| **Adasaur** | **Harness**（马具）<br>**Ocarina**（陶笛） | **Aldwell Sanctuary**, Fruma | Combat Level 115<br>完成 Quest「Burning Bonds」 | 加速快，跳跃/台阶高度高<br>操控性差，转弯严重失速 |

## 坐骑属性（Mount Stats）

每只坐骑拥有八项属性。在 Enclosure 菜单中，将鼠标悬停在坐骑鞍具上，会显示每项属性的三个数值。下方表格对这三项容易混淆的数值进行了专门说明：

| 英文名称 | 中文含义 | 说明 |
|---|---|---|
| **Current Level** | 当前等级 | 坐骑通过训练实际达到的属性等级。拾取 Powerups 可提升此值。 |
| **Level Limit** | 等级上限 | 当前可训练的最高等级。可通过 Feeding 提升。 |
| **Max Level** | 最大等级 | 属性的绝对上限。达到后只能通过 **Breeding** 继续提升。 |

> **注意：** 在背包中查看鞍具时，仅显示前两项（Current Level / Level Limit）。Max Level 仅在 Enclosure 界面中可见。

Current Level 可以通过骑乘并收集 **Powerups** 来提升，最高可提升至 Level Limit。Level Limit 则可以通过 **Feeding** 进一步提升。Max Level 是硬性上限，一旦坐骑达到此上限，只能通过 **Breeding** 突破。

坐骑八项 Max Level 的总和显示在提示信息中，称为 **Potential**，是衡量坐骑整体品质的重要参考。

八项坐骑属性如下：

- **Speed**（速度）：提升坐骑的最高速度。
- **Acceleration**（加速）：决定坐骑达到最高速度的快慢。
- **Jump Height**（跳跃高度）：提升坐骑的跳跃高度。（对于 Wyvern，此属性称为 **Altitude**（飞行高度），决定其离地面的最大飞行高度。）
- **Energy**（能量）：提升坐骑的最大 Energy。
- **Handling**（操控）：决定坐骑对转向的响应速度、转弯时的失速程度，以及可攀爬的台阶高度。
- **Toughness**（坚韧）：降低坐骑被敌人惊吓的概率；当骑手受到伤害时，坐骑有可能将玩家甩下，Toughness 可减少该概率。
- **Boost**（推进）：提升坐骑从 Boost Powerups 中获得的速度或 Energy 加成。
- **Training**（训练）：提升坐骑从 Stat Powerups 中获得的等级数量。

新购买的坐骑总 Potential 固定为 **240**，所有属性的初始状态均为 **1 / 10 / 30**（Current Level / Level Limit / Max Level）。

## 骑行与训练（Riding & Training）

召唤坐骑后，玩家会自动进入骑乘状态。此时无法攻击或施法，但仍会受到怪物伤害，且有一定概率被直接甩下；该概率可通过提升 **Toughness** 属性来降低。按住 **Shift** 可以 Dismount，前提是坐骑处于静止且接触地面的状态。

骑乘任意坐骑时，附近会频繁刷新随机 **Powerups**。只要坐骑的 Energy 未耗尽（详见「Energy」部分），触碰到 Powerups 会消耗 **2 点 Energy**，并提升坐骑八项属性中的一项，具体取决于道具的外观。提升 **Training** 属性后，所有通过 Powerups 获得的等级都会增加少量加成（例如：每道具 +1.1 级而非 +1 级）。

更罕见地，还会出现 **Boost Powerups**，这些是临时增益，效果可通过提升 **Boost** 属性增强。**Energy Boost** 可恢复少量 Energy，**Speed Boost** 可短暂大幅提升坐骑极速。它们同样消耗 Energy，且当坐骑 Energy 为 0 时无法拾取，包括本应恢复能量的 Energy Boost。

Powerups 的刷新似乎遵循一种「池」机制：如果持续不拾取某一类型的道具，后续该类型道具的刷新率会提高（甚至只刷新该类型）。这个池在不同角色之间、切换坐骑后都会保留。这意味着你可以使用另一坐骑来「塑造」可用 Powerups 的池，从而更有针对性地训练目标坐骑，以节省 Energy。

| Icon | Name |
|---|---|
| ![Speed Boost](/assets/images/guides/wynncraft/mounts/speed-boost.png) | **Speed Boost**（速度推进） |
| ![Energy Boost](/assets/images/guides/wynncraft/mounts/energy-boost.png) | **Energy Boost**（能量推进） |
| ![Speed](/assets/images/guides/wynncraft/mounts/speed.png) | **Speed**（速度） |
| ![Acceleration](/assets/images/guides/wynncraft/mounts/acceleration.png) | **Acceleration**（加速） |
| ![Jump Height / Altitude](/assets/images/guides/wynncraft/mounts/jump-height-altitude.png) | **Jump Height / Altitude**（跳跃高度 / 飞行高度） |
| ![Energy](/assets/images/guides/wynncraft/mounts/energy.png) | **Energy**（能量） |
| ![Handling](/assets/images/guides/wynncraft/mounts/handling.png) | **Handling**（操控） |
| ![Toughness](/assets/images/guides/wynncraft/mounts/toughness.png) | **Toughness**（坚韧） |
| ![Boost](/assets/images/guides/wynncraft/mounts/boost.png) | **Boost**（推进） |
| ![Training](/assets/images/guides/wynncraft/mounts/training.png) | **Training**（训练） |

### Energy

坐骑拥有一项额外属性称为 **Energy**。它显示在提示信息和屏幕左侧的绿色条中，在骑乘移动时会随时间消耗。当 Energy 完全耗尽时，坐骑的极速会略微降低；更重要的是，此时不再能通过拾取 Powerups 来升级（但道具仍会继续刷新）。

当 Energy 耗尽时，可以通过拾取 Boost Powerups 或喂食 **Crafting Materials** 来恢复 Energy，后者还能继续训练坐骑，并附带提升 Level Limit 的益处（详见下文）。最大 Energy 可通过提升 **Energy** 属性来增加。

### Feeding

在 **Enclosure** 菜单中，可以在坐骑鞍具旁的 5 个槽位（Silverbull 订阅者为 7 个）中放入 Crafting Materials 来喂食坐骑。

- **Material Level：** 坐骑无法被喂食采集等级高于其最高单项属性的材料。
- **Queue：** 坐骑会从最左侧的槽位开始依次进食。只要槽位中始终保留至少 1 个材料，你可以随时更换 Queue 中的材料而不会中断计时。

#### Feeding Time

Feeding Time 由坐骑的 **Average Limit**（八项 Level Limit 之和除以 8，向上取整）决定。随着属性提升，处理每个材料所需的时间如下表：

| Average Limit | Feeding Time |
|---|---|
| 10 | 1 分钟 |
| 12 | 5 分钟 |
| 13 | 15 分钟 |
| 14 | 30 分钟 |
| 15 | 1 小时 |
| 16 | 2 小时 |
| 17 | 3 小时 |
| 18 | 4 小时 |
| 19 | 5 小时 |
| 20+ | 6 小时 |

当 Average Limit 达到 **20 或更高**时，坐骑即可进行 **Breeding**。请注意，此值不是向上取整的；**19.5 并不满足条件**，必须严格达到 **20** 的最低值。

#### Increasing Stat Limits

每种 Crafting Material 都会提升一组不同的坐骑 Level Limit，直到该属性达到其 Max Level。

尽管书中提到了优质食物，**但目前没有证据表明喂食不同星级（✫✫✫ / ✫✫✫ / ✫✫✫）的材料在效果上有差异。**

决定属性点数的因素是**材料的等级**。此外，材料描述中属性的排列顺序决定了属性点数的分配比例。

**示例：** Level 1 材料提供总计 **12** 点属性。对于 **Oak Paper**，意味着 +8 Altitude 和 +4 Boost。对于 **Oak Planks**，则是 +6 Acceleration、+4 Toughness 和 +2 Speed。

- **Ingots**（锭）：Toughness 和 Energy
- **Gems**（宝石）：Training、Speed 和 Energy
- **Planks**（板材）：Acceleration、Toughness 和 Speed
- **Paper**（纸张）：Jump Height / Altitude 和 Boost
- **String**（线）：Boost、Handling 和 Acceleration
- **Grains**（谷物）：Speed 和 Altitude
- **Oil**（油）：Handling、Training 和 Altitude
- **Meat**（肉）：Energy 和 Acceleration

#### 材料属性速查表（Crafting Materials Quick Reference）

下方为各级别 Crafting Materials 的属性加成速查表。切换 Tab 可查看不同等级。所有表格中的属性列名均使用英文原名，以便与游戏内显示一致。

<!-- tab-group-start -->

<!-- tab: l1 -->

> **等级 1 材料** — 每组提供总计 **12** 点属性。

| Material | Speed | Acceleration | Jump Height / Altitude | Energy | Handling | Toughness | Boost | Training |
|---|---|---|---|---|---|---|---|---|
| Copper Ingot |  |  |  | +4 |  | +8 |  |  |
| Copper Gem | +4 |  |  | +2 |  |  |  | +6 |
| Oak Wood | +2 | +6 |  |  |  | +4 |  |  |
| Oak Paper |  |  | +8 |  |  |  | +4 |  |
| Wheat String |  | +2 |  |  | +4 |  | +6 |  |
| Wheat Grains | +8 |  | +4 |  |  |  |  |  |
| Gudgeon Oil |  |  | +2 |  | +6 |  |  | +4 |
| Gudgeon Meat |  | +4 |  | +8 |  |  |  |  |

<!-- tab: l10 -->

> **等级 10 材料** — 每组提供总计 **15** 点属性。

| Material | Speed | Acceleration | Altitude | Energy | Handling | Toughness | Boost | Training |
|---|---|---|---|---|---|---|---|---|
| Granite Ingot |  |  |  | +5 |  | +10 |  |  |
| Granite Gem | +5 |  |  | +2 |  |  |  | +8 |
| Birch Wood | +2 | +8 |  |  |  | +5 |  |  |
| Birch Paper |  |  | +10 |  |  |  | +5 |  |
| Barley String |  | +2 |  |  | +5 |  | +8 |  |
| Barley Grains | +10 |  | +5 |  |  |  |  |  |
| Trout Oil |  |  | +2 |  | +8 |  |  | +5 |
| Trout Meat |  | +5 |  | +10 |  |  |  |  |

<!-- tab: l20 -->

> **等级 20 材料** — 每组提供总计 **17–18** 点属性。

| Material | Speed | Acceleration | Altitude | Energy | Handling | Toughness | Boost | Training |
|---|---|---|---|---|---|---|---|---|
| Gold Ingot |  |  |  | +5 |  | +12 |  |  |
| Gold Gem | +6 |  |  | +3 |  |  |  | +9 |
| Willow Wood | +3 | +9 |  |  |  | +6 |  |  |
| Willow Paper |  |  | +12 |  |  |  | +5 |  |
| Oat String |  | +3 |  |  | +6 |  | +9 |  |
| Oat Grains | +12 |  | +5 |  |  |  |  |  |
| Salmon Oil |  |  | +3 |  | +9 |  |  | +6 |
| Salmon Meat |  | +5 |  | +12 |  |  |  |  |

<!-- tab: l30 -->

> **等级 30 材料** — 每组提供总计 **20** 点属性。

| Material | Speed | Acceleration | Altitude | Energy | Handling | Toughness | Boost | Training |
|---|---|---|---|---|---|---|---|---|
| Sandstone Ingot |  |  |  | +6 |  | +14 |  |  |
| Sandstone Gem | +6 |  |  | +3 |  |  |  | +11 |
| Acacia Wood | +3 | +11 |  |  |  | +6 |  |  |
| Acacia Paper |  |  | +14 |  |  |  | +6 |  |
| Malt String |  | +3 |  |  | +6 |  | +11 |  |
| Malt Grains | +14 |  | +6 |  |  |  |  |  |
| Carp Oil |  |  | +3 |  | +11 |  |  | +6 |
| Carp Meat |  | +6 |  | +14 |  |  |  |  |

<!-- tab: l40 -->

> **等级 40 材料** — 每组提供总计 **22** 点属性。

| Material | Speed | Acceleration | Altitude | Energy | Handling | Toughness | Boost | Training |
|---|---|---|---|---|---|---|---|---|
| Iron Ingot |  |  |  | +6 |  | +16 |  |  |
| Iron Gem | +7 |  |  | +3 |  |  |  | +12 |
| Spruce Wood | +3 | +12 |  |  |  | +7 |  |  |
| Spruce Paper |  |  | +16 |  |  |  | +6 |  |
| Hops String |  | +3 |  |  | +7 |  | +12 |  |
| Hops Grains | +16 |  | +6 |  |  |  |  |  |
| Icefish Oil |  |  | +3 |  | +12 |  |  | +7 |
| Icefish Meat |  | +6 |  | +16 |  |  |  |  |

<!-- tab: l50 -->

> **等级 50 材料** — 每组提供总计 **25–26** 点属性。

| Material | Speed | Acceleration | Altitude | Energy | Handling | Toughness | Boost | Training |
|---|---|---|---|---|---|---|---|---|
| Silver Ingot |  |  |  | +7 |  | +18 |  |  |
| Silver Gem | +8 |  |  | +4 |  |  |  | +14 |
| Jungle Wood | +4 | +14 |  |  |  | +8 |  |  |
| Jungle Paper |  |  | +18 |  |  |  | +7 |  |
| Rye String |  | +4 |  |  | +8 |  | +14 |  |
| Rye Grains | +18 |  | +7 |  |  |  |  |  |
| Piranha Oil |  |  | +4 |  | +14 |  |  | +8 |
| Piranha Meat |  | +7 |  | +18 |  |  |  |  |

<!-- tab: l60 -->

> **等级 60 材料** — 每组提供总计 **28** 点属性。

| Material | Speed | Acceleration | Altitude | Energy | Handling | Toughness | Boost | Training |
|---|---|---|---|---|---|---|---|---|
| Cobalt Ingot |  |  |  | +8 |  | +20 |  |  |
| Cobalt Gem | +9 |  |  | +4 |  |  |  | +15 |
| Dark Wood | +4 | +15 |  |  |  | +9 |  |  |
| Dark Paper |  |  | +20 |  |  |  | +8 |  |
| Millet String |  | +4 |  |  | +9 |  | +15 |  |
| Millet Grains | +20 |  | +8 |  |  |  |  |  |
| Koi Oil |  |  | +4 |  | +15 |  |  | +9 |
| Koi Meat |  | +8 |  | +20 |  |  |  |  |

<!-- tab: l70 -->

> **等级 70 材料** — 每组提供总计 **30–31** 点属性。

| Material | Speed | Acceleration | Altitude | Energy | Handling | Toughness | Boost | Training |
|---|---|---|---|---|---|---|---|---|
| Kanderstone Ingot |  |  |  | +8 |  | +22 |  |  |
| Kanderstone Gem | +10 |  |  | +4 |  |  |  | +17 |
| Light Wood | +4 | +17 |  |  |  | +10 |  |  |
| Light Paper |  |  | +22 |  |  |  | +8 |  |
| Decay String |  | +4 |  |  | +10 |  | +17 |  |
| Decay Grains | +22 |  | +8 |  |  |  |  |  |
| Gylia Oil |  |  | +4 |  | +17 |  |  | +10 |
| Gylia Meat |  | +8 |  | +22 |  |  |  |  |

<!-- tab: l80 -->

> **等级 80 材料** — 每组提供总计 **32–33** 点属性。

| Material | Speed | Acceleration | Altitude | Energy | Handling | Toughness | Boost | Training |
|---|---|---|---|---|---|---|---|---|
| Diamond Ingot |  |  |  | +9 |  | +24 |  |  |
| Diamond Gem | +10 |  |  | +4 |  |  |  | +18 |
| Pine Wood | +4 | +18 |  |  |  | +10 |  |  |
| Pine Paper |  |  | +24 |  |  |  | +9 |  |
| Rice String |  | +4 |  |  | +10 |  | +18 |  |
| Rice Grains | +24 |  | +9 |  |  |  |  |  |
| Bass Oil |  |  | +4 |  | +18 |  |  | +10 |
| Bass Meat |  | +9 |  | +24 |  |  |  |  |

<!-- tab: l90 -->

> **等级 90 材料** — 每组提供总计 **35–36** 点属性。

| Material | Speed | Acceleration | Altitude | Energy | Handling | Toughness | Boost | Training |
|---|---|---|---|---|---|---|---|---|
| Molten Ingot |  |  |  | +9 |  | +26 |  |  |
| Molten Gem | +11 |  |  | +5 |  |  |  | +20 |
| Avo Wood | +5 | +20 |  |  |  | +11 |  |  |
| Avo Paper |  |  | +26 |  |  |  | +9 |  |
| Sorghum String |  | +5 |  |  | +11 |  | +20 |  |
| Sorghum Grains | +26 |  | +9 |  |  |  |  |  |
| Molten Oil |  |  | +5 |  | +20 |  |  | +11 |
| Molten Meat |  | +9 |  | +26 |  |  |  |  |

<!-- tab: l100 -->

> **等级 100 材料** — 每组提供总计 **38** 点属性。

| Material | Speed | Acceleration | Altitude | Energy | Handling | Toughness | Boost | Training |
|---|---|---|---|---|---|---|---|---|
| Voidstone Ingot |  |  |  | +10 |  | +28 |  |  |
| Voidstone Gem | +12 |  |  | +5 |  |  |  | +21 |
| Sky Wood | +5 | +21 |  |  |  | +12 |  |  |
| Sky Paper |  |  | +28 |  |  |  | +10 |  |
| Hemp String |  | +5 |  |  | +12 |  | +21 |  |
| Hemp Grains | +28 |  | +10 |  |  |  |  |  |
| Starfish Oil |  |  | +5 |  | +21 |  |  | +12 |
| Starfish Meat |  | +10 |  | +28 |  |  |  |  |

<!-- tab: l105 -->

> **等级 105 材料** — 每组提供总计 **39** 点属性。

| Material | Speed | Acceleration | Altitude | Energy | Handling | Toughness | Boost | Training |
|---|---|---|---|---|---|---|---|---|
| Dernic Ingot |  |  |  | +10 |  | +29 |  |  |
| Dernic Gem | +12 |  |  | +5 |  |  |  | +22 |
| Dernic Wood | +5 | +22 |  |  |  | +12 |  |  |
| Dernic Paper |  |  | +29 |  |  |  | +10 |  |
| Dernic String |  | +5 |  |  | +12 |  | +22 |  |
| Dernic Grains | +29 |  | +10 |  |  |  |  |  |
| Dernic Oil |  |  | +5 |  | +22 |  |  | +12 |
| Dernic Meat |  | +10 |  | +29 |  |  |  |  |

<!-- tab: l110 -->

> **等级 110 材料** — 每组提供总计 **41** 点属性。

| Material | Speed | Acceleration | Altitude | Energy | Handling | Toughness | Boost | Training |
|---|---|---|---|---|---|---|---|---|
| Titanium Ingot |  |  |  | +11 |  | +30 |  |  |
| Titanium Gem | +13 |  |  | +5 |  |  |  | +23 |
| Maple Wood | +5 | +23 |  |  |  | +13 |  |  |
| Maple Paper |  |  | +30 |  |  |  | +11 |  |
| Jute String |  | +5 |  |  | +13 |  | +23 |  |
| Jute Grains | +30 |  | +11 |  |  |  |  |  |
| Sturgeon Oil |  |  | +5 |  | +23 |  |  | +13 |
| Sturgeon Meat |  | +11 |  | +30 |  |  |  |  |

<!-- tab: l115 -->

> **等级 115 材料** — 每组提供总计 **41–42** 点属性。

| Material | Speed | Acceleration | Altitude | Energy | Handling | Toughness | Boost | Training |
|---|---|---|---|---|---|---|---|---|
| Cinnabar Ingot |  |  |  | +11 |  | +31 |  |  |
| Cinnabar Gem | +13 |  |  | +5 |  |  |  | +23 |
| Redwood Wood | +5 | +23 |  |  |  | +13 |  |  |
| Redwood Paper |  |  | +31 |  |  |  | +11 |  |
| Heather String |  | +5 |  |  | +13 |  | +23 |  |
| Heather Grains | +31 |  | +11 |  |  |  |  |  |
| Mahseer Oil |  |  | +5 |  | +23 |  |  | +13 |
| Mahseer Meat |  | +11 |  | +31 |  |  |  |  |

<!-- tab-group-end -->

## Breeding（繁育）

繁育的操作与 Feeding 类似：将第二只坐骑的鞍具放入 Feeder 界面中，位于第一只坐骑右侧的槽位中。

要进行 Breeding，第一只坐骑的 Average Limit 必须达到 **20 或更高**。与标准 Feeding Time 计算不同，该值**不向上取整**，因此坐骑必须严格达到 **20** 的最低值。Breeding 本身需要 **六小时** 完成，并消耗两只父母坐骑，产出一只后代，后代将保留在原父母槽位中。如果后代一直留在槽位中，其他材料或坐骑将继续与后代进行 Feeding 或 Breeding。

虽然 Breeding 的精确机制尚不清楚，但大体机制如下：

- 后代的 **Current Level** 将基于两只父母中较高一方的 Current Level，并附加一定的随机浮动。
  - 如果你希望在 Breeding 时保留训练等级，只需训练其中一方父母即可，无需双方同时训练。
- 后代的 **Level Limit** 和 **Max Level**（包括其 **Potential**）基于两只父母 Level Limit 的平均值，加上一定的随机浮动和额外加成。
  - 父母的 **Max Level** 不会影响后代的属性。
  - 为了最大化后代的 Potential 增益，你应该将两只父母都 Feeding 至 Level Limit 满值，并尽量缩小双方 Level Limit 之间的差距。如果父母双方 Level Limit 差距过大，繁育出的后代可能反而不如高上限的那一方父母。
- 后代的**颜色**将是父母颜色的随机组合。**Primary Color（主色）**总是父母双方之一的颜色；**Secondary Color（副色）**有 **4%** 的概率发生变异，产生父母双方均不具备的颜色。
