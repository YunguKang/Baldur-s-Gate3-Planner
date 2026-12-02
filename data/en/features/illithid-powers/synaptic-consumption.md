---
id: synaptic-consumption
title_en: Synaptic Consumption
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Synaptic_Consumption
source_revision: 441963
source_lastmod: '2026-11-28T13:27:37Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Intelligence saving throws
- Actions
- Illithid Powers
uids:
- Target_MF_AbsorbIntellect
properties:
  Cost: Action
  'Healing: 30~300': 2d10 Healing (On initial application) + 4d10 Healing (After 1 turn) + 6d10 Healing (After 2 turns) + 8d10 Healing (After 3 turn) + 10d10 Healing (After 4 turns)
  Details:
  - INT Save (Spell save DC)
  - 'Range: 9 m (30 ft)'
  - 'Duration: 5 turns'
---

# Synaptic Consumption

> This article is about the upgraded full-illithid power. For the base partial-illithid version, see [Absorb Intellect](https://bg3.wiki/wiki/Absorb_Intellect).

**Synaptic Consumption** is an action and [illithid power](https://bg3.wiki/wiki/Illithid_power) available to [Full-Illithids](https://bg3.wiki/wiki/Full-Illithid). This action allows a full-illithid to heal over time by sapping a target's [ability scores](https://bg3.wiki/wiki/Ability_score). Initially, the ability score reduction is -5 and the healing amount is 2d10 [Hit Points](https://bg3.wiki/wiki/Hit_points), but this effect grows more potent over 5 turns. On each subsequent turn, the target's ability scores are reduced by a further -1 and the healing amount increases by 2d10 [Hit Points](https://bg3.wiki/wiki/Hit_points). On the fifth turn, the target is knocked prone.

## Description

Devour your foe, lowering all of their [Ability Scores](https://bg3.wiki/wiki/Ability_Scores) initially by 5, and by 1 each subsequent turn. Additionally, you regain 2~20 [Hit Points](https://bg3.wiki/wiki/Hit_points) per turn. This lasts for 5 turns, after which the target is left [Prone](https://bg3.wiki/wiki/Prone)

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Healing: 30~300**: 2d10 [Healing](https://bg3.wiki/wiki/Healing) (On initial application)+ 4d10 [Healing](https://bg3.wiki/wiki/Healing) (After 1 turn)+ 6d10 [Healing](https://bg3.wiki/wiki/Healing) (After 2 turns)+ 8d10 [Healing](https://bg3.wiki/wiki/Healing) (After 3 turn)+ 10d10 [Healing](https://bg3.wiki/wiki/Healing) (After 4 turns)
- **Details**
  - [INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: 9 m (30 ft)
  - Duration: 5 turns

## Technical details

UID

`Target_MF_AbsorbIntellect`

Spell flags

CannotTargetItems, CannotTargetTerrain, DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), Wildshape

## Condition: Absolute Consumption (stage 1)

**[Absolute Consumption](https://bg3.wiki/wiki/Absolute_Consumption_(stage_1))**

Duration: 1 turn

[INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- All of the creature's abilities are reduced by 5. When this effect ends, it drops [Prone](https://bg3.wiki/wiki/Prone)
- Regain 2d10 [Hit Points](https://bg3.wiki/wiki/Hit_points)

## How to learn

Used by creatures: [Full-Illithid](https://bg3.wiki/wiki/Full-Illithid)

## Notes

- This action is obtained automatically after becoming a [full-illithid](https://bg3.wiki/wiki/Full-illithid).
- The condition Absolute Consumption is lost and regained each round after an initial failed saving throw. Every turn of the effect, the ability score reduction increases by 1, starting as a -5 penalty on the first turn and ending as a -9 penalty on the final turn.
- Similar to [Absorb Intellect](https://bg3.wiki/wiki/Absorb_Intellect), the healing amount increases by 2d10 [Hit Points](https://bg3.wiki/wiki/Hit_points) each turn.
