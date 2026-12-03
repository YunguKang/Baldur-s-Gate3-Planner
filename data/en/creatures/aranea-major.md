---
id: aranea-major
title_en: Aranea Major
section: creatures
source_url: https://bg3.wiki/wiki/Aranea_Major
source_revision: 427611
source_lastmod: '2026-11-28T04:33:24Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Creature pages with no equipment
- Creature pages with no treasure
- Creature pages with no in-game
- Spiders
- Beasts
- Characters
---

# Aranea Major

## Aranea Major

- Model
- Portrait

## Stats

### Size

Medium

### Type

[Beast](beast.md)

### Race

[Spider](../races/spider.md)

- Balanced
- Explorer

## Balanced Difficulty Stats

### Level

5

### HP

24

### AC

18

### Initiative

+4

### Proficiency

+3

### Movement

9 m (30 ft)

### Weight

120 kg (240 lb)

### Darkvision

12 m (40 ft)

| STR | DEX | CON | INT | WIS | CHA |
|---|---|---|---|---|---|
| 12<br>(+1) | 18<br>(+4) | 13<br>(+1) | 3<br>(-4) | 12<br>(+1) | 4<br>(-3) |

| STR | DEX | CON | INT | WIS | CHA |
|---|---|---|---|---|---|
| +1 | +4 | +1 | -4 | +1 | -3 |

| Athletics | Acrobatics | Perception |
|---|---|---|
| 1 | 4 | 6 |

## Features

- [**Companion's Bond**](../features/passive/companions-bond.md)Receive a bonus to AC and damage equal to its proficiency bonus.
- [**Darkvision**](../features/passive/darkvision.md)Can see in the dark up to a certain distance.
- [**Opportunity Attack**](../features/passive/opportunity-attack.md)Attack an enemy moving out of reach.
- [**Prey's Scent**](../features/passive/preys-scent.md)You deal an additional 1d6 damage to targets [marked](../spells/level-1/hunters-mark.md) by your ranger.
- [**Web Walker**](../features/passive/web-walker.md)Not slowed or [enwebbed](../conditions/enwebbed.md) by web surfaces.

## Explorer Difficulty Stats

### Level

5

### HP

48

### AC

20

### Initiative

+4

### Proficiency

+5

### Movement

9 m (30 ft)

### Weight

120 kg (240 lb)

### Darkvision

12 m (40 ft)

| STR | DEX | CON | INT | WIS | CHA |
|---|---|---|---|---|---|
| 12<br>(+1) | 18<br>(+4) | 13<br>(+1) | 3<br>(-4) | 12<br>(+1) | 4<br>(-3) |

| **STR** | **DEX** | **CON** | **INT** | **WIS** | **CHA** |
|---|---|---|---|---|---|
| **+6** | **+9** | **+6** | **+1** | **+6** | **+2** |

| Athletics | Acrobatics | Perception |
|---|---|---|
| 1 | 4 | 6 |

## Features

- [**Companion's Bond**](../features/passive/companions-bond.md)Receive a bonus to AC and damage equal to its proficiency bonus.
- [**Darkvision**](../features/passive/darkvision.md)Can see in the dark up to a certain distance.
- [**Opportunity Attack**](../features/passive/opportunity-attack.md)Attack an enemy moving out of reach.
- [**Prey's Scent**](../features/passive/preys-scent.md)You deal an additional 1d6 damage to targets [marked](../spells/level-1/hunters-mark.md) by your ranger.
- [**Web Walker**](../features/passive/web-walker.md)Not slowed or [enwebbed](../conditions/enwebbed.md) by web surfaces.

## Technical

### UID

`SpiderCompanion_Summon_CompanionsBond`

### UUID

`e3161996-d439-45ff-a42a-3fdb3f76b9f4`

### Stats

`Companion_GiantSpider_5`

## Variant 1

### UID

`SpiderCompanion_Summon_ExceptionalTraining`

### UUID

`79d2361b-32d4-4a8e-9f95-531a214600ce`

### Stats

`Companion_GiantSpider_7`

## Variant 2

### UID

`SpiderCompanion_Summon_8`

### UUID

`dc33b3a3-60ba-462b-9dd2-f8327491c7db`

### Stats

`SpiderCompanion_Summon_8`

**Aranea Major** is a [spider](../races/spider.md) summoned via a [Beast Master's](../classes/subclasses/beast-master.md) [Wolf Spider Companion](../features/actions/wolf-spider-companion.md) ability, a variant of [Ranger's Companion](../features/actions/rangers-companion.md). Aranea Major is upgraded from [Aranea](aranea.md) once the Beast Master reaches level 5, and becomes [Aranea Aculeata](aranea-aculeata.md) once the Beast Master reaches level 11.

## Combat

### Attacks and actions

[Cocoon](../features/actions/cocoon.md) (Action)

Trap a creature in your web to [Cocoon](../conditions/cocooned.md) it.

- [DEX](../core-rules/abilities/dexterity.md) [Save](../core-rules/saving-throws.md)
- Melee: 1.5 m (5 ft)

[Venomous Bite](../features/actions/venomous-bite-wolf-spider-companion.md) (Action)

Bite a target to deal 1d8 + Dexterity Modifier [Piercing](../core-rules/damage-types/piercing.md) damage and possibly [Poison](../conditions/poisoned.md) it.

- [CON](../core-rules/abilities/constitution.md) [Save](../core-rules/saving-throws.md)
- Melee: 1.5 m (5 ft)

[Web](../features/actions/web-spider.md) (Action)

Expel a thick, flammable webbing that slows creatures within and possibly [Enwebs](../conditions/enwebbed.md) them.

- [DEX](../core-rules/abilities/dexterity.md) [Save](../core-rules/saving-throws.md)
- Range: 18 m (60 ft)
- AoE: 3 m (10 ft) Radius

Because of the [Prey's Scent](../features/passive/preys-scent.md) passive, Beast Master rangers may wish to attack the target marked by [Hunter's Mark](../spells/level-1/hunters-mark.md) for optimal damage.

### At higher levels

As the Ranger gains levels, Aranea Major grows as well until it evolves into Aranea Aculeata at level 11:

#### Level 7

- Lupus Major gains the passive [Exceptional Training](../features/passive/exceptional-training.md), granting it:

[Dash](../features/actions/dash-bonus-action.md) (Bonus Action)

Cover more distance this turn: double your [Movement Speed](../core-rules/resources.md).

- Range: Self

[Disengage: Bonus Action](../features/actions/disengage-bonus-action.md) (Bonus Action)

Retreat safely. Moving won't provoke [Opportunity Attacks](../features/passive/opportunity-attack.md).

- Range: Self

[Help](../features/actions/help-bonus-action.md) (Bonus Action)

Help an ally in need.

Remove [Burning](../conditions/burning.md), [Downed](../conditions/downed.md), [Ensnared](../conditions/ensnared-ensnaring-strike.md), [Entangled](../conditions/entangled.md), [Enwebbed](../conditions/enwebbed.md), [Prone](../conditions/technical/prone-status-group.md), [Sleeping](../conditions/sleeping.md).

- Range: 1.5 m (5 ft)

#### Level 8

- Aranea Major has 42 [hit points](../core-rules/hit-points.md) (84 on Explorer difficulty) and 18 [Armour Class](../core-rules/armour-class.md).
