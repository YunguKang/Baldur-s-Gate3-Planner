---
id: zephyr-flash
title_en: Zephyr Flash
section: features/actions
source_url: https://bg3.wiki/wiki/Zephyr_Flash
source_revision: 430867
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Weapon actions
- Dexterity saving throws
- Actions
- Sources of Thunder damage
- Bugs
- Rush actions
uids:
- Rush_MAG_ZephyrFlash
properties:
  Cost: Action
  'Damage: 6~48': 6d8 Thunder
  Details:
  - 'DEX Save (DC 15) (On Save: Targets still take half damage.)'
  - 'AoE: 12 m (40 ft) Line'
  - 'Recharge: Short rest'
---

# Zephyr Flash

**Zephyr Flash** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by users of [Nyrulna](../../equipment/weapons/nyrulna.md) that pushes enemies and possibly bleeds them.

## Description

Rush forward, creating an air vortex that blasts foes and possibly inflicts [Bleeding](../../conditions/bleeding.md).

Doesn't provoke Opportunity Attacks.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~48**: 6d8 [Thunder](../../core-rules/damage-types/thunder.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15) (On Save: Targets still take half damage.)
  - AoE: 12 m (40 ft) Line
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Rush_MAG_ZephyrFlash`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 3 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## How to learn

Granted by items:

- [Nyrulna](../../equipment/weapons/nyrulna.md)

## Notes

- The attack also pushes targets back by 2 m (7 ft) if it hits.

## Bugs

- Targets take 3d8 [Thunder](../../core-rules/damage-types/thunder.md) damage on a successful saving throw.
