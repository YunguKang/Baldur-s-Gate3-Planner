---
id: riposte
title_en: Riposte
section: features/actions
source_url: https://bg3.wiki/wiki/Riposte
source_revision: 449301
source_lastmod: '2026-11-28T13:21:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee weapon attacks
- Reactions
- Combat manoeuvres
uids:
- Target_Riposte
properties:
  Cost: Reaction + Superiority Die
  Damage: Normal weapon damage + Superiority Die
  Details:
  - Melee Weapon Attack Roll
  - 'Range: 2 m (7 ft)'
---

# Riposte

> For the reaction that triggers this class action, see [Riposte](../passive/riposte-passive-feature.md).

**Riposte** is a [Battle Master](../../classes/subclasses/battle-master.md) combat manoeuvre triggered by a reaction. This ability allows the Battle Master to counterattack with a melee weapon strike against an enemy who misses with a melee attack.

## Description

Retaliate with a formidable strike when a creature misses you with a melee attack.

## Properties

- **Cost**: [Reaction](../../core-rules/resources.md) + [Superiority Die](../other/superiority-die.md)
- **Damage**: Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: 2 m (7 ft)

## At higher levels

At level 10 with [Improved Combat Superiority](../passive/improved-combat-superiority.md) the damage bonus increases from 1d8 to 1d10.

## Technical details

UID

`Target_Riposte`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Classes:

- Class level 3: [Battle Master](../../classes/subclasses/battle-master.md)

Granted by features:

- [Riposte](../passive/riposte-passive-feature.md)

## Notes

- Riposte only triggers from melee attacks (including melee spell attacks) made within 2 m (7 ft) away. This is slightly longer than the normal weapon range of 1.5 m (5 ft) but less than [Extra Reach](../../equipment/weapon-properties/extra-reach.md) range of 2.5 m (8 ft). This means Riposte cannot counter attacks made at full range from [pikes](../../equipment/other/pikes.md) and similar weapons.
- Unlike a normal [Opportunity Attack](../passive/opportunity-attack.md), Riposte does not require the character be actively wielding a melee weapon in order to use it. If triggered while wielding a ranged weapon, the character automatically switches to their melee weapon before performing the riposte.
  - If a melee weapon is not equipped, the riposte is performed with an [Unarmed Strike](unarmed-strike.md) instead.
