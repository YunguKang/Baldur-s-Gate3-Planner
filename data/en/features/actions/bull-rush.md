---
id: bull-rush
title_en: Bull Rush
section: features/actions
source_url: https://bg3.wiki/wiki/Bull_Rush
source_revision: 408293
source_lastmod: '2026-11-28T13:27:37Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Actions which use weapon action DC
- Actions
- Movement-expending actions
- Bugs
- Actions that push or pull
- Rush actions
uids:
- Rush_MAG_Barbarian_Armor_Trample
properties:
  Cost: Action + Movement Speed
  Details:
  - STR Save (Weapon action DC)
  - 'AoE: 9 m (30 ft) Line'
  - 'Pushes: 3 m (10 ft)'
  - 'Recharge: Per turn'
---

# Bull Rush

**Bull Rush** is a special class action granted by [The Mighty Cloth](https://bg3.wiki/wiki/The_Mighty_Cloth) that lets the wearer charge forward and potentially knock over all enemies along the path.

## Description

Charge forward and possibly knock your foes back 3 m (10 ft).

Doesn't provoke Opportunity Attacks.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed)
- **Details**
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))
  - AoE: 9 m (30 ft) Line
  - Pushes: 3 m (10 ft)
  - Recharge: Per turn

## Technical details

UID

`Rush_MAG_Barbarian_Armor_Trample`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## How to learn

Granted by items:

- [The Mighty Cloth](https://bg3.wiki/wiki/The_Mighty_Cloth)

## Notes

- The effect is applied in a 2 m (7 ft) radius along the charge path.
- Unlike Shove, this does not show the potential trajectories of the targets.

## Bugs

- The in-game tooltip is not accurate. It is duplicated from the similar [Primal Stampede](https://bg3.wiki/wiki/Primal_Stampede) ability. In particular, the tooltip says Bull Rush does damage, knocks targets prone, and is only available while [Raging](https://bg3.wiki/wiki/Rage), none of which are true.
- The combat log erroneously shows the formula for [spell save DC](https://bg3.wiki/wiki/Spell_save_DC), often showing a calculation that does not add up to the final DC. The actual value is calculated using [weapon action DC](https://bg3.wiki/wiki/Weapon_action_DC).
