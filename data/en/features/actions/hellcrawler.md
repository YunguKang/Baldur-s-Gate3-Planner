---
id: hellcrawler
title_en: Hellcrawler
section: features/actions
source_url: https://bg3.wiki/wiki/Hellcrawler
source_revision: 330558
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Bonus actions
- Sources of Fire damage
- Bugs
- Teleportation actions
uids:
- Target_MAG_Legendary_HellCrawler
- Projectile_MAG_Infernal_MistyStep_Fireball
properties:
  Cost: Bonus Action
  'Damage: 2~16': 2d8 Fire
  Details:
  - DEX Save (DC 15)
  - 'Range: 18 m (60 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Creates Area: Fire'
  - 'Recharge: Short rest'
---

# Hellcrawler

**Hellcrawler** is a class action granted by the [Helldusk Boots](../../equipment/footwear/helldusk-boots.md) that teleports the wearer and deals [Fire](../../core-rules/damage-types/fire.md) damage around the target location.

## Description

Teleport to an area and deal 2d8 [Fire](../../core-rules/damage-types/fire.md) damage where you land. The impact blast spreads in a 3 m (10 ft) zone.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 2~16**: 2d8 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)
  - Range: 18 m (60 ft)
  - AoE: 3 m (10 ft) Radius
  - Creates Area: Fire
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UIDs

`Target_MAG_Legendary_HellCrawler`

Teleport action

`Projectile_MAG_Infernal_MistyStep_Fireball`

Explosion triggered after teleporting

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Area: Fire

**[Fire](../../core-rules/surfaces/fire-surface.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Deals 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn. Type: [Surface](../../core-rules/areas.md) Condition: Burning **[Burning](../../conditions/burning.md)**Duration: 1 turn • Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Granted by items:

- [Helldusk Boots](../../equipment/footwear/helldusk-boots.md)

## Notes

- Without immunity to [Burning](../../conditions/burning.md) (e.g. from [Helldusk Armour](../../equipment/armour/helldusk-armour.md)), the fire surface created when teleporting will immediately burn the user for 1d4 [Fire](../../core-rules/damage-types/fire.md).

## Bugs

- While the action itself is not a spell, the explosion triggered after teleporting is classified as a level 1 [Evocation](../../lists/evocation.md) spell. As a result, it interacts with spell-specific effects such as [Elemental Affinity: Damage](../passive/elemental-affinity-damage.md), [Empowered Evocation](../passive/empowered-evocation.md), or [Fiery Return](../passive/fiery-return.md).
- Enemies who successfully roll a saving throw against this effect receive only 1d8 [Fire](../../core-rules/damage-types/fire.md) damage instead of 2d8/2 [Fire](../../core-rules/damage-types/fire.md) damage.
