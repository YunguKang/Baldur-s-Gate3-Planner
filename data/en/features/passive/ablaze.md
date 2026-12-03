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

**Ablaze** is a toggleable passive feature available to conjured Flaming Spheres. It allows the Flaming Sphere to deal AoE [Fire](../../core-rules/damage-types/fire.md) damage and leave a trail of fire.

## Description

When the sphere is ablaze, it leaves behind a [Fire](../../core-rules/surfaces/fire-surface.md) surface and deals 2d6 [Fire](../../core-rules/damage-types/fire.md) to nearby creatures and objects.

## Properties

- **Details**

- Toggleable

## Technical details

UID

`FlamingSphere_State`

Property flags: Highlighted, IsToggled, ToggledDefaultAddToHotbar, ToggledDefaultOn

## Condition: Flaming Sphere

**[Flaming Sphere](../../conditions/flaming-sphere-condition.md)**

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Enemies and objects within 1.5 m (5 ft) of the sphere at end of their turn take 2d6 [Fire](../../core-rules/damage-types/fire.md) damage. On a successful save, it still takes half damage.

## How to learn

Used by creatures:

- [Flaming Sphere (creature)](../../creatures/flaming-sphere-creature.md)

## Bugs

- This ability always uses the caster's Wisdom to determine the spellcasting DC, regardless of the summoner's actual spellcasting ability.
- Flaming Spheres with this feature toggled on, only when cast at [Level 2 Spell Slot](../../spells/spells.md), do not trigger [Opportunity Attacks](opportunity-attack.md).

## Brief preview

Leaves behind a [fire surface](../../core-rules/surfaces/fire-surface.md) and deals 2d6 [fire](../../core-rules/damage-types/fire.md) to nearby creatures. Can be toggled.
