---
id: zephyr-break
title_en: Zephyr Break
section: features/actions
source_url: https://bg3.wiki/wiki/Zephyr_Break
source_revision: 430865
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Strength saving throws
- Actions
- Sources of Thunder damage
- Bugs
- Actions that push or pull
uids:
- Zone_MAG_ZephyrBreak
properties:
  Cost: Action
  'Damage: 6~36': 6d6 Thunder
  Details:
  - 'STR Save (Spell save DC) (On Save: Targets still take half damage. [ See: Bugs ])'
  - 'Range: 12 m (40 ft)'
  - 'Pushes: 5 m (17 ft)'
  - 'Recharge: Short rest'
---

# Zephyr Break

**Zephyr Break** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by users of [Nyrulna](../../equipment/weapons/nyrulna.md) that pushes enemies and deals weapon damage.

## Description

Zephyr Break imitates the effects of the spell [Gust of Wind](../../spells/level-2/gust-of-wind.md) while dealing thunder damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~36**: 6d6 [Thunder](../../core-rules/damage-types/thunder.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.*[See: Bugs]*)
  - Range: 12 m (40 ft)
  - Pushes: 5 m (17 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Zone_MAG_ZephyrBreak`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), IsDefaultWeaponAction

## Condition: Off Balance

**[Off Balance](../../conditions/off-balance.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- The affected entity has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Ability Checks](../../core-rules/abilities.md), and [Attack Rolls](../../core-rules/attacks.md) against the entity have [Advantage](../../core-rules/advantage.md).
- Removed by taking damage or when [Helped](help.md).

## How to learn

Granted by items:

- [Nyrulna](../../equipment/weapons/nyrulna.md)

## Notes

- Despite Zephyr Break being listed as a "Level 2 Evocation Spell", this ability can be used while [Raging](rage.md).

## Bugs

- Targets take 3d6 [Thunder](../../core-rules/damage-types/thunder.md) damage on a successful saving throw.
