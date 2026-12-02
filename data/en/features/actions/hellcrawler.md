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

**Hellcrawler** is a class action granted by the [Helldusk Boots](https://bg3.wiki/wiki/Helldusk_Boots) that teleports the wearer and deals [Fire](https://bg3.wiki/wiki/Fire) damage around the target location.

## Description

Teleport to an area and deal 2d8 [Fire](https://bg3.wiki/wiki/Fire) damage where you land. The impact blast spreads in a 3 m (10 ft) zone.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Damage: 2~16**: 2d8 [Fire](https://bg3.wiki/wiki/Fire)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 15)
  - Range: 18 m (60 ft)
  - AoE: 3 m (10 ft) Radius
  - Creates Area: Fire
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## Technical details

UIDs

`Target_MAG_Legendary_HellCrawler`

Teleport action

`Projectile_MAG_Infernal_MistyStep_Fireball`

Explosion triggered after teleporting

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Area: Fire

**[Fire](https://bg3.wiki/wiki/Fire_(surface))**Duration: 2 turnsAoE: 2 m (7 ft) Radius Deals 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage per turn. Type: [Surface](https://bg3.wiki/wiki/Area#Surface) Condition: Burning **[Burning](https://bg3.wiki/wiki/Burning)**Duration: 1 turn • Takes 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage per turn.

## How to learn

Granted by items:

- [Helldusk Boots](https://bg3.wiki/wiki/Helldusk_Boots)

## Notes

- Without immunity to [Burning](https://bg3.wiki/wiki/Burning) (e.g. from [Helldusk Armour](https://bg3.wiki/wiki/Helldusk_Armour)), the fire surface created when teleporting will immediately burn the user for 1d4 [Fire](https://bg3.wiki/wiki/Fire).

## Bugs

- While the action itself is not a spell, the explosion triggered after teleporting is classified as a level 1 [Evocation](https://bg3.wiki/wiki/Evocation) spell. As a result, it interacts with spell-specific effects such as [Elemental Affinity: Damage](https://bg3.wiki/wiki/Elemental_Affinity:_Damage), [Empowered Evocation](https://bg3.wiki/wiki/Empowered_Evocation), or [Fiery Return](https://bg3.wiki/wiki/Fiery_Return).
- Enemies who successfully roll a saving throw against this effect receive only 1d8 [Fire](https://bg3.wiki/wiki/Fire) damage instead of 2d8/2 [Fire](https://bg3.wiki/wiki/Fire) damage.
