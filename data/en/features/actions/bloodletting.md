---
id: bloodletting
title_en: Bloodletting
section: features/actions
source_url: https://bg3.wiki/wiki/Bloodletting
source_revision: 437741
source_lastmod: '2026-11-28T13:28:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Weapon actions
- Melee weapon attacks
- Actions
- Sources of Necrotic damage
uids:
- Target_MAG_WeaponAction_Leech
properties:
  Cost: Action
  'Damage: 1~6 + modifiers': Normal weapon damage + Proficiency bonus Weapon + 1d6 Necrotic
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Bloodletting

**Bloodletting** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Artificial Leech (+1)](../../equipment/weapons/artificial-leech-plus-1.md) that deals additional [Necrotic](../../core-rules/damage-types/necrotic.md) damage and makes the target [bleed](../../conditions/bleeding.md). It cannot be used by player characters, even with the weapon equipped.

## Description

Pierce an enemy's flesh and possible make them [Bleed](../../conditions/bleeding.md). Some [undead](../../races/undead.md) and [constructs](../../creatures/construct.md) can't suffer bleeding.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~6 + modifiers**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Weapon](../../equipment/weapons/weapons.md)+ 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_Leech`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 2 turns

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## How to learn

Granted by items:

- [Artificial Leech (+1)](../../equipment/weapons/artificial-leech-plus-1.md)
