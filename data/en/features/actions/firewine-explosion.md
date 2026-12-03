---
id: firewine-explosion
title_en: Firewine Explosion
section: features/actions
source_url: https://bg3.wiki/wiki/Firewine_Explosion
source_revision: 344227
source_lastmod: '2026-11-28T13:27:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Fire damage
- Bugs
uids:
- Projectile_CRE_BreweryKobolds_FirewineBelly_Explosion
properties:
  Cost: Action
  'Damage: 2~12': 2d6 Fire
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take full damage. [ See: Bugs ])'
  - 'AoE: 4 m (13 ft) Radius'
  - 'Creates Area: Fire'
---

# Firewine Explosion

**Firewine Explosion** is an explosion that is triggered when fire ignites the corpse of a [kobold](https://bg3.wiki/wiki/Kobold) affected by [Firewine Belly](https://bg3.wiki/wiki/Firewine_Belly).

## Description

Fire ignites the alcohol remaining in the corpse, creating an explosion.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~12**: 2d6 [Fire](https://bg3.wiki/wiki/Fire)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Targets still take full damage.*[See: Bugs]*)
  - AoE: 4 m (13 ft) Radius
  - Creates Area: Fire

## Technical details

UID

`Projectile_CRE_BreweryKobolds_FirewineBelly_Explosion`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), ImmediateCast, [IsTrap](https://bg3.wiki/wiki/IsTrap_(spell_flag))

## Area: Fire

**[Fire](https://bg3.wiki/wiki/Fire_(surface))**Duration: 3 turnsAoE: 2 m (7 ft) Radius Deals 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage per turn. Type: [Surface](https://bg3.wiki/wiki/Area#Surface) Condition: Burning **[Burning](https://bg3.wiki/wiki/Burning)**Duration: 1 turn • Takes 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage per turn.

## How to learn

Other ways to learn:

- Used when a [kobold](https://bg3.wiki/wiki/Kobold) with the [Firewine Belly](https://bg3.wiki/wiki/Firewine_Belly) condition is killed with [Fire](https://bg3.wiki/wiki/Fire) damage.

## Bugs

- On save, targets take (4d6)/2 [Fire](https://bg3.wiki/wiki/Fire) damage instead of (2d6)/2 [Fire](https://bg3.wiki/wiki/Fire) damage which is effectively full damage.
