---
id: corvus-major
title_en: Corvus Major
section: creatures
source_url: https://bg3.wiki/wiki/Corvus_Major
source_revision: 417325
source_lastmod: '2026-11-28T04:33:24Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Creature pages with no UID
- Creature pages with no UUID
- Creature pages with no stats
- Creature pages with no equipment
- Creature pages with no treasure
- Creature pages with no in-game
- Creature pages with galleries
- Ravens
- Beasts
- Characters
---

# Corvus Major

## Corvus Major

- Model
- Portrait

## Stats

### Size

Small

### Type

[Beast](beast.md)

### Race

[Raven](../races/raven.md)

- Balanced
- Explorer

## Balanced Difficulty Stats

### Level

5

### HP

21

### AC

19

### Initiative

+2

### Proficiency

+3

### Movement

9 m (30 ft)

### Weight

7 kg (14 lb)

### Darkvision

0 m (0 ft)

| STR | DEX | CON | INT | WIS | CHA |
|---|---|---|---|---|---|
| 6<br>(-2) | 14<br>(+2) | 10<br>(0) | 3<br>(-4) | 12<br>(+1) | 6<br>(-2) |

| STR | DEX | CON | INT | WIS | CHA |
|---|---|---|---|---|---|
| -2 | +2 | 0 | -4 | +1 | -2 |

## Features

- [**Companion's Bond**](../features/passive/companions-bond.md)Receive a bonus to AC and damage equal to its proficiency bonus.
- [**Opportunity Attack**](../features/passive/opportunity-attack.md)Attack an enemy moving out of reach.
- [**Prey's Scent**](../features/passive/preys-scent.md)You deal an additional 1d6 damage to targets [marked](../spells/level-1/hunters-mark.md) by your ranger.

## Explorer Difficulty Stats

### Level

5

### HP

42

### AC

21

### Initiative

+2

### Proficiency

+5

### Movement

9 m (30 ft)

### Weight

7 kg (14 lb)

### Darkvision

0 m (0 ft)

| STR | DEX | CON | INT | WIS | CHA |
|---|---|---|---|---|---|
| 6<br>(-2) | 14<br>(+2) | 10<br>(0) | 3<br>(-4) | 12<br>(+1) | 6<br>(-2) |

| **STR** | **DEX** | **CON** | **INT** | **WIS** | **CHA** |
|---|---|---|---|---|---|
| **+3** | **+7** | **+5** | **+1** | **+6** | **+3** |

## Features

- [**Companion's Bond**](../features/passive/companions-bond.md)Receive a bonus to AC and damage equal to its proficiency bonus.
- [**Opportunity Attack**](../features/passive/opportunity-attack.md)Attack an enemy moving out of reach.
- [**Prey's Scent**](../features/passive/preys-scent.md)You deal an additional 1d6 damage to targets [marked](../spells/level-1/hunters-mark.md) by your ranger.

## Technical

### UID

`RavenCompanion_Summon_CompanionsBond`

### UUID

`c390b2fc-7039-4600-bd5d-e96380dd72e9`

### Stats

`Companion_Raven_5`

## Variant 1

### UID

`RavenCompanion_Summon_ExceptionalTraining`

### UUID

`7a74e578-0a94-4f66-a192-4cda690fc041`

### Stats

`Companion_Raven_7`

## Variant 2

### UID

`RavenCompanion_Summon_8`

### UUID

`32f19a95-cbd0-4c3e-965c-b5cbc3ab67cf`

### Stats

`Companion_Raven_8`

**Corvus Major** is a [raven](../races/raven.md) summoned via a [Beast Master's](../classes/subclasses/beast-master.md) [Dire Raven Companion](../features/actions/dire-raven-companion.md) ability, a variant of [Ranger's Companion](../features/actions/rangers-companion.md). Corvus Major is upgraded from [Corvus](corvus.md) once the Beast Master reaches level 5, and becomes [Corvus Celer](corvus-celer.md) once the Beast Master reaches level 11.

## Combat

### Attacks and actions

[Bad Omen](../features/actions/bad-omen.md) (Action)

Hurl one of your feathers at a target to mark it as cursed.

- [WIS](../core-rules/abilities/wisdom.md) [Save](../core-rules/saving-throws.md)
- Range: 9 m (30 ft)
- Recharge: Per turn

[Beak Attack](../features/actions/beak-attack-dire-raven.md) (Action)

Peck at a target.

- Melee: 1.5 m (5 ft)

[Fly](../features/actions/fly-class-action.md) (Movement Speed (Half cost))

Fly to a target position

- Range: 18 m (60 ft)

[Rend Vision](../features/actions/rend-vision-dire-raven.md) (Action)

Attack a creature's eyes and [Blind](../conditions/blinded.md) it.

- Melee: 1.5 m (5 ft)

Because of the [Prey's Scent](../features/passive/preys-scent.md) passive, Beast Master rangers may wish to attack the target marked by [Hunter's Mark](../spells/level-1/hunters-mark.md) for optimal damage.

### At higher levels

As the Ranger gains levels, Corvus Major grows as well, evolving to [Corvus Celer](corvus-celer.md) at level 11:

#### Level 7

- Corvus Major gains the passive [Exceptional Training](../features/passive/exceptional-training.md), granting it:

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

- Corvus Major has 32 [hit points](../core-rules/hit-points.md) (64 on Explorer difficulty) and 19 [Armour Class](../core-rules/armour-class.md).
