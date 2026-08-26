---
title: "Wynncraft 团队副本指南"
game_version: "2.2.0"
updated: "2026-08-19"
category: "raids"
---

::: info
**注意：** 本页面仍在建设中，部分内容可能不完整。

**信息来源**：本文内容翻译自 Wynncraft Wiki —— [Raids](https://wynncraft.wiki.gg/wiki/Raids)。另有[个人攻略](/guides/wynncraft-raid-strategy.html)页面可供参考。
:::

**团队副本（Raids）** 是多人协作的组队活动，包含挑战关卡与 Boss 战。该玩法在 **1.20「Gavel Reborn」**版本中引入，并在 **2.1「Rekindled World」**中重做，设计理念为"以团队为核心的 Dungeon"，强调玩家之间的配合。Raids 是 **Aspects（天赋）** 和大部分 **Mastery Tomes（精通之书）** 的唯一来源。

![Raids 概览](/assets/images/guides/wynncraft/raids/raids-overview.png)

![Aspects 与 Tomes](/assets/images/guides/wynncraft/raids/raids-aspects-tomes.gif)

虽然 **Combat Level 65** 以下的玩家可以参与 Raids，但超过该等级后，必须前往 **Silverbull Company Headquarters** 南翼与 **Raid Chief** 对话，加入 **Raid Syndicate（副本公会）** 才能继续参加。

## 副本概述（Overview）

### 开始副本（Starting a Raid）

![副本界面](/assets/images/guides/wynncraft/raids/raid-interface.png)

可以通过与副本对应的 **Raid Keeper** 交互，或使用 **Party Finder** 的排队功能来进入副本。

要"准备就绪（Ready Up）"，玩家必须在背包中持有该副本对应的 **Rune（符文）**。当队伍中的所有成员都准备就绪后，副本即可开始。如果队伍中少于 4 人，系统将自动将队伍放入匹配队列，以填补剩余的玩家空位。匹配成功后，匹配的多个队伍将在副本期间临时合并，副本结束后恢复原队伍状态。单人准备就绪时同样适用此规则。

如果队伍的 4 名成员均来自同一个 Guild，则可以开启 Guild Raid（公会副本）。

![Rune](/assets/images/guides/wynncraft/raids/raid-rune.gif)

### 副本结构（Structure）

所有副本均包含 **3 个挑战房间（Challenge rooms）** 和 **1 个 Boss 房间**[^1]。

每个挑战房间开始前都会有 _instructions（说明）_，简要介绍该房间的挑战目标。队伍必须完成每个挑战房间的目标才能继续前进。如果玩家在挑战房间中死亡，将变为旁观者，直到该房间完成。

每个挑战房间结束后，队伍会进入一个"_buff room_（增益房间）"。每位玩家可以从提供的 2 个增益宝箱中选择 1 个（Rookie III 及以上为 3 个），获得持续到副本结束的增益效果。每个增益宝箱随机提供该副本特有的 5 种增益之一，队伍中的每位玩家看到的选项并不相同。选择其中一个宝箱后，其他宝箱将关闭。该房间还设有铁匠（Blacksmith），可修理已制作的装备（Crafted equipment）。队伍可以前往房间尽头继续进入下一个挑战。

第三个"增益房间"之后，队伍会进入一个短暂的 _Interlude room_，随后与副本 Boss 交战。击败 Boss 后，屏幕上将显示"_Raid Completed!_"，并解锁 Rewards Chest（奖励宝箱）。

如需了解各副本的具体挑战房间和增益效果，请参阅各副本的独立页面。

### 计时器（Timer）

副本开始时，队伍会获得一个初始计时器。该计时器在说明阶段、增益房间和插曲房间中不会减少。开始每个挑战会增加时间，完成挑战后还会额外增加 1 分钟。

如果计时器归零，副本将立即失败。

### 动态难度缩放（Scaling）

副本中的怪物会根据每位玩家的 **Combat Level** 动态调整属性。例如，一名 Combat Level 60 的玩家看到的怪物有 40,000 HP，而 Combat Level 100 的玩家看到的同一只怪物有 90,000 HP。因此，如果一名 Level 100 的玩家对该怪物造成 13,500 点伤害（相当于其 HP 的 15%），那么对 Level 60 的玩家而言，该怪物的剩余 HP 为 34,000，而对 Level 100 的玩家则为 76,500，反之亦然。缩放同样适用于其他属性，如玩家受到的伤害。

这意味着无论玩家等级如何，每个玩家对怪物的相对影响力是相同的。

### 其他机制（Other Mechanics）

- 每个服务器同一时间只能有一个队伍进入同一个副本；系统会检查当前服务器状态，如果副本已被占用，队伍将被自动转移到其他服务器。
- 如果玩家在副本期间断开连接，重新连接后将成为旁观者，直到下一个房间过渡。
  - 处于旁观状态的玩家仍可在"增益房间"中选择增益，但存活的队友可以推进房间进度，从而跳过该选择。
- Raids 直接给予玩家固定数量的 **Combat XP**，无法贡献给 Guild。

## 副本列表（List of Raids）

| 副本图标与名称 | 最低 Combat Level | 任务要求 | 消耗 | Boss | Tomes |
|---|---|---|---|---|---|
| ![Nest of the Grootslangs](/assets/images/guides/wynncraft/raids/raid-nest-of-the-grootslangs.png)<br>**Nest of the Grootslangs** | 54 | The Worm Holes[^2] | 1 <br> **Az Rune** | Grootslang Wyrmling | Weapon<br>Defensive<br>Expertise<br>Mysticism<br>Marathon |
| ![Orphion's Nexus of Light](/assets/images/guides/wynncraft/raids/raid-orphions-nexus.png)<br>**Orphion's Nexus of Light** | 79 | The Realm of Light[^2] | 1 <br> **Uth Rune** | Orphion, Fading Light<br>The Parasite | Weapon<br>Expertise |
| ![The Canyon Colossus](/assets/images/guides/wynncraft/raids/raid-canyon-colossus.png)<br>**The Canyon Colossus** | 95 | The Breaking Point[^2] | 1 <br> **Tol Rune** | The Canyon Colossus | Defensive<br>Mysticism<br>Marathon |
| ![The Nameless Anomaly](/assets/images/guides/wynncraft/raids/raid-nameless-anomaly.png)<br>**The Nameless Anomaly** | 103 | A Journey Further | 1 <br> **Tol Rune** | The Nameless | Weapon<br>Expertise |
| ![The Wartorn Palace](/assets/images/guides/wynncraft/raids/raid-wartorn-palace.png)<br>**The Wartorn Palace** | 119 | Apotheosis[^2] | 1 <br> **Ek Rune** | Anathema | Defensive<br>Mysticism<br>Marathon |

## 副本分部（The Raid Division）

**副本分部（Raid Division）** 是 **Silverbull Trading Company** 的一个分支，也是第二个发布的 Silverbull Syndicate。副本分部追踪玩家的副本进度，允许玩家升级并解锁未来副本中的新特权。

完成任意副本可获得 **100 Raiding Experience**。失败的副本不会奖励经验。

| Rank | 头衔 | 所需 XP | 累计 XP | 特权 |
|---|---|---|---|---|
| 1 | Rookie I | 0 | 0 | 解锁 1 个 Raid Gambit 槽位 |
| 2 | Rookie II | 150 | 150 | Guild Raids 中 +1 Aspect 抽取 |
| 3 | Rookie III | 300 | 450 | +1 副本增益选择 |
| 4 | Sentinel I | 500 | 950 | +2 基础奖励抽取, +1 Raid Gambit 选择 |
| 5 | Sentinel II | 750 | 1,700 | Guild Raids 中 +1 Aspect 抽取 |
| 6 | Sentinel III | 1,150 | 2,850 | +1 Aspect 槽位 |
| 7 | Admiral | 1,700 | 4,550 | +1 Raid Gambit 选择 |
| 8 | Commander | 2,400 | 6,950 | +2 基础奖励抽取 |
| 9 | Master | 3,400 | 10,350 | +1 Raid Gambit 选择 |
| 10 | Grandmaster | 10,350 | 20,700 | - |

### Silverbull Gambits（银牛赌注）

![Silverbull Gambits](/assets/images/guides/wynncraft/raids/silverbull-gambits.png)

**Silverbull Gambits** 是副本分部提供的一种可选的负面修改器，玩家可以在副本中对自己施加这些修改器以获得更丰厚的奖励。这些修改器通过副本界面中的旗帜访问，视觉上表现为"赌注水晶"。点击水晶可启用/禁用 Gambit，Raid Sigil 的外观会根据启用的 Gambit 数量发生变化。

![Gambit 槽位](/assets/images/guides/wynncraft/raids/gambit-slots.png)

17 种 Gambit 中每次随机提供 4 种，玩家可以选择其中 3 种，第 4 种只是额外的备选项。Gambit 选项对所有玩家都相同，每天 **1:00 PM（东部时间）**刷新。

第一个 Gambit 槽位在加入 Raid Division 时解锁；第二、三、四个槽位分别在达到 Sentinel I、Admiral 和 Master 等级时解锁。

每启用一个 Gambit，奖励宝箱中的 Reward Pulls 和 Aspect Pulls 都会增加；启用多个 Gambit 会按叠加规则提供更多奖励。详见下文「奖励」部分。

| 名称 | 描述 |
|---|---|
| %{#fca400}**Anemic's**% | 无法在 **1** 秒内恢复超过 **10%** 最大生命值。 |
| %{#aa2b01}**Arcane Incontinent's**% | 普通攻击现在消耗 **5** 点 Mana。 |
| %{#fc8456}**Bleeding Warrior's**% | 每缺少 **1%** 生命值，攻击力降低 **1%**。 |
| %{#06b9e3}**Burdened Pacifist's**% | 每击杀 **2** 只怪物，受到的治疗量减少 **10%**，持续 **10** 秒。 |
| %{#fc3ca6}**Cursed Alchemist's**% | 整个副本中不能使用超过 **3** 个消耗品。[^3] |
| %{#6449fc}**Dull Blade's**% | 单次攻击对怪物造成的伤害不能超过其最大生命值的 **30%**。 |
| %{#fcc051}**Eroded Speedster's**% | 在挑战房间中每 25 秒损失 **3%** 最大生命值。[^4] |
| %{#4eb4fc}**Farsighted's**% | 对距离 **3 格**以内的怪物造成的伤害降低 **90%**。 |
| %{#fc6c44}**Foreseen Swordsman's**% | 连续命中怪物 **4** 次后，该怪物对你的攻击获得 **90%** 抗性，持续 **0.4** 秒。 |
| %{#d98832}**Famished's**% | 副本增益选择减少 **1** 个。 |
| %{#fc4949}**Hemophiliac's**% | 每次受到的攻击至少造成 **5%** 最大生命值的伤害。 |
| %{#53fcf9}**Ingenuous Mage's**% | Mana 每秒最多只能恢复 **+10** 点。[^5] |
| %{#bd3ffc}**Leaden Fighter's**% | 每超过最大 Mana **40%** 的 **1%**，法术 Mana 消耗增加 **1%**。 |
| %{#510473}**Maddening Mage's**% | 每施放 **15** 个法术后，会随机施放你职业的 2nd spell。[^6] |
| %{#87fc6a}**Myopic's**% | 对距离 **12 格**或更远的怪物造成的伤害降低 **90%**。 |
| %{#e8fc65}**Outworn Soldier's**% | 法术至少消耗 **20** 点 Mana。[^7] |
| %{#ccfff4}**Shattered Mortal's**% | 每次死亡后，在本副本剩余时间内造成的伤害降低 **15%**。 |
| %{#839bc9}**Fallen Angel's**% | 在空中停留 **3** 秒后，无法以任何方式恢复生命值。该效果在着陆后持续 **5** 秒。 |
| %{#7d6f6f}**Fatalist's**% | 受到伤害时，额外增加自上次受击以来每秒 **2%** 的伤害。（最高 **40%**） |
| %{#6e0a43}**Sadist's**% | 在 **6** 秒内未造成伤害后，每秒损失 **2%** 当前 HP。 |
| %{#2abf2a}**Empath's**% | 当你周围 **6 格**内的玩家受到伤害时，你也会承受该伤害的 **25%**。 |

## 公会副本（Guild Raids）

![Guild Raid Sigil](/assets/images/guides/wynncraft/raids/guild-raid-sigil.png)

Guild Raids（公会副本） 是标准副本的困难版本，面向更有经验的玩家。当队伍中的所有成员都属于同一个 Guild，或他们的 Guild 之间存在外交联盟关系时，可以开启。

如果条件满足，Raid Sigil 将从标准的公牛图标变为火焰图标，并默认启用 Guild Raid。点击 Sigil 可以选择加入或退出；如果至少有一名玩家选择退出，则将运行标准副本。

**改动内容：**

- 怪物获得更多生命值并造成更高伤害。
- 部分房间的调整增加了新的机制，使挑战更加困难。
- Boss 的现有攻击获得显著增强，并获得全新的攻击和机制。

更多具体细节请参阅各副本的独立页面。

公会副本会奖励所属公会的 Season Rating (SR) 和 Aspects，同时奖励升级 Guild 所需 Guild XP 的 0.1%。如果成员并非都来自同一个公会，奖励将按比例分配给每个成员的公会。

公会最多可同时持有 **40 个 Aspects**。与 Guild Tomes 类似，Aspects 可以由公会 Owner 或 Chiefs 自由分配给成员。

## 奖励（Rewards）

![Rewards Chest](/assets/images/guides/wynncraft/raids/rewards-chest.png)

成功完成副本后，玩家可以从 Rewards Chest（奖励宝箱） 中获得奖励。奖励宝箱的抽取次数基于以下因素：

- 玩家当前的 Combat Level。
- 存活完成挑战：+1 Aspect Pull 和 +3 Reward Pulls；死亡完成挑战仅奖励 +2 Reward Pulls。[^1]
- 第 1 个 Gambit：+1 Aspect Pull, +1 Reward Pull
- 第 2 个 Gambit：+2 Aspect Pulls, +3 Reward Pulls
- 第 3 个 Gambit：+3 Aspect Pulls, +5 Reward Pulls
- Guild Raid（公会副本）加成。

在领取奖励前完成额外的副本将丢弃之前副本的奖励。

### 每日奖励（Daily Bonuses）

每天首次完成每个副本，可额外获得 **+60 Raiding Experience**、**+5 Reward Pulls**、**+1 Aspect Pulls** 和 **+1 Reward Reroll**。这通过"Ready"按钮显示为蓝色，以及悬停提示上的"_Daily Bonuses Available_"来指示。

拥有 **Silverbull Subscription** 时，每日奖励翻倍。

还可以使用 Raid Daily Bonus Refresh tokens 将奖励额外刷新最多 3 次。

每日奖励每天 **12:00 AM（东部时间）**刷新。

### Aspects（天赋）

Aspects 是副本专属奖励，与其他奖励分开，位于奖励 UI 的顶部。Aspects 为职业和流派技能提供各种增益。Aspects 不在背包中占据物品栏，而是存储在 **Ability Tree** 中，并在账号下的所有职业间共享。

每个副本的 Aspect Pool 包含 3 个 Mythic Aspects、5-6 个 Fabled Aspects 和 8-9 个 Legendary Aspects。该池每周五 **1:00 PM（东部时间）**随机刷新。

请查看 Aspects 主页面以了解所有可获得的 Aspects。

### 奖励池（Reward Pool）

每个副本的奖励可以从任意副本中查看。奖励不受 Loot Bonus 和 Loot Quality 影响。

奖励的数量和等级始终与玩家当前的 Combat Level 匹配。

- Mastery Tomes（精通之书）
- 副本专属装备（Raid-Exclusive Equipment）
- Wards（护符）
- Emeralds（绿宝石）
- Crafter Bags（工匠背包）
- Charms（护符）
- Powders（粉末）
- Corkian Amplifiers（科金增幅器）
- Ability Shards（能力碎片）

## 注释（Notes）

[^1]: Orphion's Nexus of Light 是一个特例，它有两个 Boss；第一个 Boss 算作额外的挑战，因此提供更多抽取次数。

[^2]: 该任务每个账号只需完成一次。账号下的所有职业都可以参与该副本，无需再次完成任务，只要满足 Combat Level 要求即可。

[^3]: 使用消耗品时会播放"bong"音效，消耗品用完后会播放"玻璃破碎"音效；药水和制作消耗品自然计入此限制，但 Trinkets（包括可消耗型如 Purified Void Essence）不计入。

[^4]: 该效果在整个副本期间持续。死亡时计时暂停。

[^5]: 这是一个硬性上限，所有获得 Mana 的方式都会受到影响。

[^6]: 会播放类似"打喷嚏"的音效来提示 spell misfire，并消耗原本法术的 Mana。由 Madness 和 Sorcery 施放的法术也计入此计数，这可能导致 Madness 误施放一个移动法术；某些覆盖初始施放的法术（如 Trickster's Bamboozle）仍会正常施放，然后触发一个额外的误施法术。因此，误施不会覆盖这些覆盖类法术。

[^7]: Transcendence 仍然有效。不适用于由 Madness 施放的法术。

---