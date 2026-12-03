---
id: frigid-blade
title_en: Frigid Blade
section: features/actions
source_url: https://bg3.wiki/wiki/Frigid_Blade
source_revision: 418718
source_lastmod: '2026-11-28T13:24:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Unobtainable
- Weapon actions
- Constitution saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Cold damage
- Bugs
uids:
- Target_MAG_WeaponAction_FrigidBlade
properties:
  Cost: Action
  Damage: Normal weapon damage + Proficiency bonus Cold
  Details:
  - Melee Weapon Attack Roll
  - CON Save (Weapon action DC + 2)
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Frigid Blade

|  | This article is about content – such as characters, quests, items, or mechanics – that **does not appear in normal gameplay** as of Patch 8, but can still be accessed through third party tools. |
|---|---|

**Frigid Blade** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Allandra's Whelm](../../equipment/weapons/allandras-whelm.md).

## Description

You add your [Proficiency Bonus](../../core-rules/proficiency.md) as [Cold](../../core-rules/damage-types/cold.md) Damage.

When the attack hits, apply [Frostbitten](../../conditions/frostbitten.md). The creature takes 1d4 [Cold](../../core-rules/damage-types/cold.md) damage when making a weapon attack.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)
  - Range: Normal weapon range
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_FrigidBlade`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Frostbitten

**[Frostbitten](../../conditions/frostbitten.md)**

Duration: 3 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- Affected entity takes 1d4 [Cold](../../core-rules/damage-types/cold.md) damage when attacking with a weapon.

## How to learn

Granted by items:

- [Allandra's Whelm](../../equipment/weapons/allandras-whelm.md)

## Bugs

- The spell applies [Frostbitten](../../conditions/frostbitten.md), but the tooltip appears to invoke [Frostbite](../../conditions/frostbite.md).
