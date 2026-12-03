---
id: ram
title_en: Ram
section: features/actions
source_url: https://bg3.wiki/wiki/Ram
source_revision: 422132
source_lastmod: '2026-11-28T13:26:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Bonus actions
- Sources of Fire damage
- Bugs
uids:
- Target_FlamingSphere_Ram
- Target_FlamingSphere_Ram_3
- Target_FlamingSphere_Ram_4
- Target_FlamingSphere_Ram_5
- Target_FlamingSphere_Ram_6
properties:
  Cost: Bonus Action
  'Damage: 2~12': 2d6 Fire
  Details:
  - 'DEX Save (Spell save DC) (On Save: Target still takes half damage.)'
  - 'Melee: 1.5 m (5 ft)'
---

# Ram

> This article is about the ability used by Flaming Spheres. For the version used by Hell Spheres, see [Ram (Hell Sphere)](ram-hell-sphere.md).

**Ram** is the main attack available to conjured [Flaming Spheres](../../creatures/flaming-sphere-creature.md). It allows the Flaming Sphere to slam into a target, dealing [Fire](../../core-rules/damage-types/fire.md) damage which scales with the level of spell slot used to cast [Flaming Sphere](../../spells/level-2/flaming-sphere.md).

## Description

Slam into an enemy creature or object. On a successful save, the target still takes half damage.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 2~12**: 2d6 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Target still takes half damage.)
  - Melee: 1.5 m (5 ft)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Deals an additional 1d6 [Fire](../../core-rules/damage-types/fire.md) damage for each spell level above 2nd used to cast [Flaming Sphere](../../spells/level-2/flaming-sphere.md).

## Technical details

UIDs

`Target_FlamingSphere_Ram`

Base version

`Target_FlamingSphere_Ram_3`

Level 3 upcasted version

`Target_FlamingSphere_Ram_4`

Level 4 upcasted version

`Target_FlamingSphere_Ram_5`

Level 5 upcasted version

`Target_FlamingSphere_Ram_6`

Level 6 upcasted version

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Flaming Sphere](../../spells/level-2/flaming-sphere.md)

## Notes

- [Ethereal](../passive/ethereal.md) characters can not be targeted by this ability.

## Bugs

- This attack always uses the caster's Wisdom to determine the spellcasting DC, regardless of the summoner's actual spellcasting ability.
