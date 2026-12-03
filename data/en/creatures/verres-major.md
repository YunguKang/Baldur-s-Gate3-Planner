---
id: verres-major
title_en: Verres Major
section: creatures
source_url: https://bg3.wiki/wiki/Verres_Major
source_revision: 427598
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
- Boars
- Beasts
- Characters
---

# Verres Major

## Verres Major

- Model
- Portrait

## Stats

### Size

Medium

### Type

[Beast](beast.md)

### Race

[Boar](../races/boar.md)

- Balanced
- Explorer

## Balanced Difficulty Stats

### Level

5

### HP

27

### AC

14

### Initiative

0

### Proficiency

+3

### Weight

80 kg (160 lb)

### Darkvision

0 m (0 ft)

| STR | DEX | CON | INT | WIS | CHA |
|---|---|---|---|---|---|
| 15<br>(+2) | 11<br>(0) | 12<br>(+1) | 2<br>(-4) | 9<br>(-1) | 5<br>(-3) |

| STR | DEX | CON | INT | WIS | CHA |
|---|---|---|---|---|---|
| +2 | 0 | +1 | -4 | -1 | -3 |

## Features

- [**Companion's Bond**](../features/passive/companions-bond.md)Receive a bonus to AC and damage equal to its proficiency bonus.
- [**Opportunity Attack**](../features/passive/opportunity-attack.md)Attack an enemy moving out of reach.
- [**Prey's Scent**](../features/passive/preys-scent.md)You deal an additional 1d6 damage to targets [marked](../spells/level-1/hunters-mark.md) by your ranger.

## Explorer Difficulty Stats

### Level

5

### HP

54

### AC

16

### Initiative

0

### Proficiency

+5

### Weight

80 kg (160 lb)

### Darkvision

0 m (0 ft)

| STR | DEX | CON | INT | WIS | CHA |
|---|---|---|---|---|---|
| 15<br>(+2) | 11<br>(0) | 12<br>(+1) | 2<br>(-4) | 9<br>(-1) | 5<br>(-3) |

| **STR** | **DEX** | **CON** | **INT** | **WIS** | **CHA** |
|---|---|---|---|---|---|
| **+7** | **+5** | **+6** | **+1** | **+4** | **+2** |

## Features

- [**Companion's Bond**](../features/passive/companions-bond.md)Receive a bonus to AC and damage equal to its proficiency bonus.
- [**Opportunity Attack**](../features/passive/opportunity-attack.md)Attack an enemy moving out of reach.
- [**Prey's Scent**](../features/passive/preys-scent.md)You deal an additional 1d6 damage to targets [marked](../spells/level-1/hunters-mark.md) by your ranger.

## Technical

### UID

`BoarCompanion_Summon_CompanionsBond`

### UUID

`4ab10523-7e35-4a68-9afa-4839c484c579`

### Stats

`Companion_Boar_5`

## Variant 1

### UID

`BoarCompanion_Summon_ExceptionalTraining`

### UUID

`f756eba3-1140-4be4-96f7-ca9706be60b6`

### Stats

`Companion_Boar_7`

## Variant 2

### UID

`BoarCompanion_Summon_8`

### UUID

`a6297d2a-5c08-4206-a661-00a776802160`

### Stats

`Companion_Boar_8`

**Verres Major** is a [boar](../races/boar.md) summoned via a [Beast Master's](../classes/subclasses/beast-master.md) [Boar Companion](../features/actions/boar-companion.md) ability, a variant of [Ranger's Companion](../features/actions/rangers-companion.md). Verres Major is upgraded from [Verres](verres.md) once the Beast Master reaches level 5, and becomes [Verres Calamitosus](verres-calamitosus.md) once the Beast Master reaches level 11.

## Combat

### Attacks and actions

[Boar Charge](../features/actions/boar-charge.md) (Action)

Charge forward, attacking all enemies in the way and possibly knocking them [Prone](../conditions/prone.md).

Doesn't provoke [Opportunity Attacks](../features/passive/opportunity-attack.md).

- [STR](../core-rules/abilities/strength.md) [Save](../core-rules/saving-throws.md)
- AoE: 9 m (30 ft) Line

[Tusk Attack](../features/actions/tusk-attack-boar.md) (Action)

Gore a target.

- Melee: 1.5 m (5 ft)

[Rage](../features/actions/rage-boar.md) (Bonus Action)

Go into a frenzy, increasing your size and becoming stronger through raw anger.

While raging, your melee attacks deal an additional 2+1d4 [Slashing](../core-rules/damage-types/slashing.md)*[[See Notes](../features/actions/rage-boar.md)]* damage.

You gain [Resistance](../core-rules/resistances.md) to physical damage, and [Advantage](../core-rules/advantage.md) on Strength [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md).

You can use [Frenzied Strike (Boar)](../features/actions/frenzied-strike-boar.md).

- Range: Self
- Recharge: Per combat

[Frenzied Strike](../features/actions/frenzied-strike-boar.md) (Bonus Action)

Gore an enemy as a bonus action while in a fit of rage.

- Melee: 1.5 m (5 ft)

Because of the [Prey's Scent](../features/passive/preys-scent.md) passive, Beast Master rangers may wish to attack the target marked by [Hunter's Mark](../spells/level-1/hunters-mark.md) for optimal damage.

### At higher levels

As the Ranger gains levels, Verres Major will grow as well until it transforms into [Verres Calamitosus](verres-calamitosus.md) at level 11:

#### Level 7

- Verres Major gains the passive [Exceptional Training](../features/passive/exceptional-training.md), granting it:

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

- Verres Major has 51 [hit points](../core-rules/hit-points.md) (102 on Explorer difficulty) and 15 [Armour Class](../core-rules/armour-class.md).
