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

> This article is about the ability used by Flaming Spheres. For the version used by Hell Spheres, see [Ram (Hell Sphere)](https://bg3.wiki/wiki/Ram_(Hell_Sphere)).

**Ram** is the main attack available to conjured [Flaming Spheres](https://bg3.wiki/wiki/Flaming_Sphere_(creature)). It allows the Flaming Sphere to slam into a target, dealing [Fire](https://bg3.wiki/wiki/Fire) damage which scales with the level of spell slot used to cast [Flaming Sphere](https://bg3.wiki/wiki/Flaming_Sphere).

## Description

Slam into an enemy creature or object. On a successful save, the target still takes half damage.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Damage: 2~12**: 2d6 [Fire](https://bg3.wiki/wiki/Fire)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Target still takes half damage.)
  - Melee: 1.5 m (5 ft)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Deals an additional 1d6 [Fire](https://bg3.wiki/wiki/Fire) damage for each spell level above 2nd used to cast [Flaming Sphere](https://bg3.wiki/wiki/Flaming_Sphere).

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

[IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## How to learn

Used by creatures: [Flaming Sphere](https://bg3.wiki/wiki/Flaming_Sphere)

## Notes

- [Ethereal](https://bg3.wiki/wiki/Ethereal) characters can not be targeted by this ability.

## Bugs

- This attack always uses the caster's Wisdom to determine the spellcasting DC, regardless of the summoner's actual spellcasting ability.
