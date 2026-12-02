---
id: absorb-intellect
title_en: Absorb Intellect
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Absorb_Intellect
source_revision: 442008
source_lastmod: '2026-11-28T13:26:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Intelligence saving throws
- Actions
- Bugs
- Illithid Powers
- Sources of healing
uids:
- Target_TAD_AbsorbIntellect
properties:
  Cost: Action
  'Healing: 15~120': 1d8 Healing (On initial application) + 2d8 Healing (After 1 turn) + 3d8 Healing (After 2 turns) + 4d8 Healing (After 3 turn) + 5d8 Healing (After 4 turns)
  Details:
  - INT Save (Spell save DC)
  - 'Range: 9 m (30 ft)'
  - 'Recharge: Short rest'
  - 'Duration: 5 turns'
---

# Absorb Intellect

> This article is about the illithid power. For the upgraded [full-illithid](https://bg3.wiki/wiki/Full-illithid) version, see [Synaptic Consumption](https://bg3.wiki/wiki/Synaptic_Consumption).

**Absorb Intellect** is an [illithid power](https://bg3.wiki/wiki/Illithid_powers) which saps a target's [Intelligence](https://bg3.wiki/wiki/Intelligence) and heals the user over time. The healing per turn and Intelligence reduction starts at 1d8 [Hit Points](https://bg3.wiki/wiki/Hit_points) and -1 respectively and increases by a stacking 1d8 [Hit Points](https://bg3.wiki/wiki/Hit_points) and -1 reduction each subsequent turn for 5 turns.

## Description

Gobble up a foe's intellect, lowering their [Intelligence](https://bg3.wiki/wiki/Intelligence) by 1 per turn and healing your wounds for 5 turns.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Healing: 15~120**: 1d8 [Healing](https://bg3.wiki/wiki/Healing) (On initial application)+ 2d8 [Healing](https://bg3.wiki/wiki/Healing) (After 1 turn)+ 3d8 [Healing](https://bg3.wiki/wiki/Healing) (After 2 turns)+ 4d8 [Healing](https://bg3.wiki/wiki/Healing) (After 3 turn)+ 5d8 [Healing](https://bg3.wiki/wiki/Healing) (After 4 turns)
- **Details**
  - [INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: 9 m (30 ft)
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Duration: 5 turns

## Technical details

UID

`Target_TAD_AbsorbIntellect`

Spell flags

CannotTargetItems, CannotTargetTerrain, DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Absorbed Intellect (stage 1)

**[Absorbed Intellect](https://bg3.wiki/wiki/Absorbed_Intellect_(stage_1))**

Duration: 1 turn

[INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- [Intelligence](https://bg3.wiki/wiki/Intelligence) is being reduced by 1.
- Regain 1d8 [Hit Points](https://bg3.wiki/wiki/Hit_points)

## How to learn

Other ways to learn:

- Unlock from the [illithid power](https://bg3.wiki/wiki/Illithid_power) skill tree with a [Mind Flayer Parasite Specimen](https://bg3.wiki/wiki/Mind_Flayer_Parasite_Specimen) after obtaining one of the following:
  - [Perilous Stakes](https://bg3.wiki/wiki/Perilous_Stakes)
  - [Displacer Beast Shape](https://bg3.wiki/wiki/Displacer_Beast_Shape)

## Notes

- The Absorbed Intellect condition is lost and regained each round after an initial failed saving throw. Every turn of the effect, the amount of Intelligence lost increases by 1, starting as a -1 penalty on the first turn and ending as a -5 penalty on the final turn.*[See: Bugs]*

## Bugs

- There is a brief instant where each stage of the Absorbed Intellect condition overlaps with the next, causing both Intelligence penalties to apply at the same time and causing a creature to become [Atrophied](https://bg3.wiki/wiki/Atrophied) if its Intelligence becomes 0 in that brief instant. For example, a creature with 9 Intelligence becomes Atrophied when [Absorbed Intellect (Stage 4)](https://bg3.wiki/wiki/Absorbed_Intellect_(stage_4)) becomes [Absorbed Intellect (Stage 5)](https://bg3.wiki/wiki/Absorbed_Intellect_(stage_5)).
