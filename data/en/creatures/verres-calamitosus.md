---
id: verres-calamitosus
title_en: Verres Calamitosus
section: creatures
source_url: https://bg3.wiki/wiki/Verres_Calamitosus
source_revision: 424634
source_lastmod: '2026-11-28T04:33:24Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Creature pages with no equipment
- Creature pages with no treasure
- Creature pages with no in-game
- Boars
- Beasts
- Characters
---

# Verres Calamitosus

## Verres Calamitosus

- Model
- Portrait

## Stats

### Size

[Medium](../core-rules/creature-size.md)

### Type

[Beast](beast.md)

### Race

[Bear](../races/bear.md)

- Balanced
- Explorer

## Balanced Difficulty Stats

### Level

11

### HP

85

### AC

17

### Initiative

0

### Proficiency

+4

### Weight

250 kg (500 lb)

### Darkvision

0 m (0 ft)

| STR | DEX | CON | INT | WIS | CHA |
|---|---|---|---|---|---|
| 15<br>(+2) | 11<br>(0) | 16<br>(+3) | 2<br>(-4) | 9<br>(-1) | 5<br>(-3) |

| STR | DEX | CON | INT | WIS | CHA |
|---|---|---|---|---|---|
| +2 | 0 | +3 | -4 | -1 | -3 |

## Features

- [**Bestial Fury**](../features/passive/bestial-fury.md)Grants all your companions an extra attack.
- [**Companion's Bond**](../features/passive/companions-bond.md)Receive a bonus to AC and damage equal to its proficiency bonus.
- [**Exceptional Training**](../features/passive/exceptional-training.md)Can [Dash](../features/actions/dash-bonus-action.md), [Disengage](../features/actions/disengage-bonus-action.md), and [Help](../features/actions/help-bonus-action.md) with bonus actions.
- [**Opportunity Attack**](../features/passive/opportunity-attack.md)Attack an enemy moving out of reach.
- [**Prey's Scent**](../features/passive/preys-scent.md)You deal an additional 1d6 damage to targets [marked](../spells/level-1/hunters-mark.md) by your ranger.

## Explorer Difficulty Stats

### Level

11

### HP

170

### AC

19

### Initiative

0

### Proficiency

+6

### Weight

250 kg (500 lb)

### Darkvision

0 m (0 ft)

| STR | DEX | CON | INT | WIS | CHA |
|---|---|---|---|---|---|
| 15<br>(+2) | 11<br>(0) | 16<br>(+3) | 2<br>(-4) | 9<br>(-1) | 5<br>(-3) |

| **STR** | **DEX** | **CON** | **INT** | **WIS** | **CHA** |
|---|---|---|---|---|---|
| **+8** | **+6** | **+9** | **+2** | **+5** | **+3** |

## Features

- [**Bestial Fury**](../features/passive/bestial-fury.md)Grants all your companions an extra attack.
- [**Companion's Bond**](../features/passive/companions-bond.md)Receive a bonus to AC and damage equal to its proficiency bonus.
- [**Exceptional Training**](../features/passive/exceptional-training.md)Can [Dash](../features/actions/dash-bonus-action.md), [Disengage](../features/actions/disengage-bonus-action.md), and [Help](../features/actions/help-bonus-action.md) with bonus actions.
- [**Opportunity Attack**](../features/passive/opportunity-attack.md)Attack an enemy moving out of reach.
- [**Prey's Scent**](../features/passive/preys-scent.md)You deal an additional 1d6 damage to targets [marked](../spells/level-1/hunters-mark.md) by your ranger.

## Technical

### UID

`BoarCompanion_Summon_Final`

### UUID

`aa0bc9e6-65db-4471-9c35-8ff3412212d6`

### Stats

`Companion_Boar_11`

**Verres Calamitosus** is a [boar](../races/boar.md) summoned via a [Beast Master's](../classes/subclasses/beast-master.md) [Boar Companion](../features/actions/boar-companion.md) ability, a variant of [Ranger's Companion](../features/actions/rangers-companion.md). Verres Calamitosus is the fully upgraded form of [Verres](verres.md) and [Verres Major](verres-major.md) once the Beast Master reaches level 11.

## Combat

### Attacks and actions

[Boar Charge](../features/actions/boar-charge.md) (Action)

Charge forward, attacking all enemies in the way and possibly knocking them [Prone](../conditions/prone.md).

Doesn't provoke [Opportunity Attacks](../features/passive/opportunity-attack.md).

- [STR](../core-rules/abilities/strength.md) [Save](../core-rules/saving-throws.md)
- AoE: 9 m (30 ft) Line

[Dash](../features/actions/dash-bonus-action.md) (Bonus Action)

Cover more distance this turn: double your [Movement Speed](../core-rules/resources.md).

- Range: Self

[Disengage: Bonus Action](../features/actions/disengage-bonus-action.md) (Bonus Action)

Retreat safely. Moving won't provoke [Opportunity Attacks](../features/passive/opportunity-attack.md).

- Range: Self

[Frenzied Strike](../features/actions/frenzied-strike-boar.md) (Bonus Action)

Gore an enemy as a bonus action while in a fit of rage.

- Melee: 1.5 m (5 ft)

[Help](../features/actions/help-bonus-action.md) (Bonus Action)

Help an ally in need.

Remove [Burning](../conditions/burning.md), [Downed](../conditions/downed.md), [Ensnared](../conditions/ensnared-ensnaring-strike.md), [Entangled](../conditions/entangled.md), [Enwebbed](../conditions/enwebbed.md), [Prone](../conditions/technical/prone-status-group.md), [Sleeping](../conditions/sleeping.md).

- Range: 1.5 m (5 ft)

[Kick Up Muck](../features/actions/kick-up-muck.md) (Action)

Slather a target in mud, [Slowing](../conditions/mud-drenched.md) them.

- Range: Self
- AoE: 9 m (30 ft) Cone

[Rage](../features/actions/rage-boar.md) (Bonus Action)

Go into a frenzy, increasing your size and becoming stronger through raw anger.

While raging, your melee attacks deal an additional 2+1d4 [Slashing](../core-rules/damage-types/slashing.md)*[[See Notes](../features/actions/rage-boar.md)]* damage.

You gain [Resistance](../core-rules/resistances.md) to physical damage, and [Advantage](../core-rules/advantage.md) on Strength [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md).

You can use [Frenzied Strike (Boar)](../features/actions/frenzied-strike-boar.md).

- Range: Self
- Recharge: Per combat

[Tusk Attack](../features/actions/tusk-attack-boar.md) (Action)

Gore a target.

- Melee: 1.5 m (5 ft)

Due to the [Prey's Scent](../features/passive/preys-scent.md) passive, Beast Master rangers may wish to attack the target marked by [Hunter's Mark](../spells/level-1/hunters-mark.md) for optimal damage.
