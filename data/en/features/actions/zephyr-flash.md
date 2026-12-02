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

**Zephyr Flash** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by users of [Nyrulna](https://bg3.wiki/wiki/Nyrulna) that pushes enemies and possibly bleeds them.

## Description

Rush forward, creating an air vortex that blasts foes and possibly inflicts [Bleeding](https://bg3.wiki/wiki/Bleeding).

Doesn't provoke Opportunity Attacks.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 6~48**: 6d8 [Thunder](https://bg3.wiki/wiki/Thunder)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 15) (On Save: Targets still take half damage.)
  - AoE: 12 m (40 ft) Line
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## Technical details

UID

`Rush_MAG_ZephyrFlash`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Bleeding

**[Bleeding](https://bg3.wiki/wiki/Bleeding)**

Duration: 3 turns

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 15)

- Takes 2 [Slashing](https://bg3.wiki/wiki/Slashing)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage at the start of each turn and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by healing.

## How to learn

Granted by items:

- [Nyrulna](https://bg3.wiki/wiki/Nyrulna)

## Notes

- The attack also pushes targets back by 2 m (7 ft) if it hits.

## Bugs

- Targets take 3d8 [Thunder](https://bg3.wiki/wiki/Thunder) damage on a successful saving throw.
