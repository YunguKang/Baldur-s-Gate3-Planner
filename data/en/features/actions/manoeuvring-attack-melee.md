---
id: manoeuvring-attack-melee
title_en: Manoeuvring Attack (Melee)
section: features/actions
source_url: https://bg3.wiki/wiki/Manoeuvring_Attack_(Melee)
source_revision: 444250
source_lastmod: '2026-11-28T13:25:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Combat manoeuvres
uids:
- Target_ManeuveringAttack
properties:
  Cost: Action
  Cost on hit: Superiority Die
  Damage: Normal weapon damage + Superiority Die
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
---

# Manoeuvring Attack (Melee)

> This article is about the melee weapon action. For the ranged version, see [Manoeuvring Attack (Ranged)](https://bg3.wiki/wiki/Manoeuvring_Attack_(Ranged)). For the passive feature that grants both weapon actions, see [Manoeuvring Attack](../passive/manoeuvring-attack.md).

**Manoeuvring Attack (Melee)** is a [Battle Master](../../classes/subclasses/battle-master.md) weapon action. After landing this melee attack, the Battle Master can grant an ally bonus [movement speed](../../core-rules/resources.md) and immunity to [opportunity attacks](../passive/opportunity-attack.md) for one turn.

## Description

Attack an enemy. On a hit, you can use [Forced Manoeuvre](forced-manoeuvre.md) on an ally, increasing their movement speed.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Superiority Die](../other/superiority-die.md)
- **Damage**: Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range

## At higher levels

At level 10 with [Improved Combat Superiority](../passive/improved-combat-superiority.md) the damage bonus increases from 1d8 to 1d10.

## Technical details

UID

`Target_ManeuveringAttack`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Grants:

- [Forced Manoeuvre](forced-manoeuvre.md)

## Condition: Manoeuvring Attack

**[Manoeuvring Attack](https://bg3.wiki/wiki/Manoeuvring_Attack_(condition))**

Duration: 1 turn

- Can use [Forced Manoeuvre](forced-manoeuvre.md).

## How to learn

Classes:

- Class level 3: [Battle Master](../../classes/subclasses/battle-master.md)

Granted by features:

- [Manoeuvring Attack](../passive/manoeuvring-attack.md)
