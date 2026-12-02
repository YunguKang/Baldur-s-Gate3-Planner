---
id: ablaze
title_en: Ablaze
section: features/passive
source_url: https://bg3.wiki/wiki/Ablaze
source_revision: 448515
source_lastmod: '2026-11-28T13:22:29Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
- Toggleable passive features
uids:
- FlamingSphere_State
properties:
  _: Toggleable
---

# Ablaze

**Ablaze** is a toggleable passive feature available to conjured Flaming Spheres. It allows the Flaming Sphere to deal AoE [Fire](https://bg3.wiki/wiki/Fire) damage and leave a trail of fire.

## Description

When the sphere is ablaze, it leaves behind a [Fire](https://bg3.wiki/wiki/Fire_(surface)) surface and deals 2d6 [Fire](https://bg3.wiki/wiki/Fire) to nearby creatures and objects.

## Properties

- **Details**

- Toggleable

## Technical details

UID

`FlamingSphere_State`

Property flags: Highlighted, IsToggled, ToggledDefaultAddToHotbar, ToggledDefaultOn

## Condition: Flaming Sphere

**[Flaming Sphere](https://bg3.wiki/wiki/Flaming_Sphere_(condition))**

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Enemies and objects within 1.5 m (5 ft) of the sphere at end of their turn take 2d6 [Fire](https://bg3.wiki/wiki/Fire) damage. On a successful save, it still takes half damage.

## How to learn

Used by creatures:

- [Flaming Sphere (creature)](https://bg3.wiki/wiki/Flaming_Sphere_(creature))

## Bugs

- This ability always uses the caster's Wisdom to determine the spellcasting DC, regardless of the summoner's actual spellcasting ability.
- Flaming Spheres with this feature toggled on, only when cast at [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots), do not trigger [Opportunity Attacks](https://bg3.wiki/wiki/Opportunity_Attack).

## Brief preview

Leaves behind a [fire surface](https://bg3.wiki/wiki/Fire_(surface)) and deals 2d6 [fire](https://bg3.wiki/wiki/Fire) to nearby creatures. Can be toggled.
