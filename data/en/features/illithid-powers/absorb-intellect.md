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

> This article is about the illithid power. For the upgraded [full-illithid](../../races/full-illithid.md) version, see [Synaptic Consumption](synaptic-consumption.md).

**Absorb Intellect** is an [illithid power](illithid-powers.md) which saps a target's [Intelligence](../../core-rules/abilities/intelligence.md) and heals the user over time. The healing per turn and Intelligence reduction starts at 1d8 [Hit Points](../../core-rules/hit-points.md) and -1 respectively and increases by a stacking 1d8 [Hit Points](../../core-rules/hit-points.md) and -1 reduction each subsequent turn for 5 turns.

## Description

Gobble up a foe's intellect, lowering their [Intelligence](../../core-rules/abilities/intelligence.md) by 1 per turn and healing your wounds for 5 turns.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Healing: 15~120**: 1d8 [Healing](../../core-rules/healing.md) (On initial application)+ 2d8 [Healing](../../core-rules/healing.md) (After 1 turn)+ 3d8 [Healing](../../core-rules/healing.md) (After 2 turns)+ 4d8 [Healing](../../core-rules/healing.md) (After 3 turn)+ 5d8 [Healing](../../core-rules/healing.md) (After 4 turns)
- **Details**
  - [INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 9 m (30 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Duration: 5 turns

## Technical details

UID

`Target_TAD_AbsorbIntellect`

Spell flags

CannotTargetItems, CannotTargetTerrain, DisableBlood, [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Absorbed Intellect (stage 1)

**[Absorbed Intellect](../../conditions/absorbed-intellect-stage-1.md)**

Duration: 1 turn

[INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- [Intelligence](../../core-rules/abilities/intelligence.md) is being reduced by 1.
- Regain 1d8 [Hit Points](../../core-rules/hit-points.md)

## How to learn

Other ways to learn:

- Unlock from the [illithid power](illithid-powers.md) skill tree with a [Mind Flayer Parasite Specimen](../../items/consumables/mind-flayer-parasite-specimen.md) after obtaining one of the following:
  - [Perilous Stakes](perilous-stakes.md)
  - [Displacer Beast Shape](displacer-beast-shape.md)

## Notes

- The Absorbed Intellect condition is lost and regained each round after an initial failed saving throw. Every turn of the effect, the amount of Intelligence lost increases by 1, starting as a -1 penalty on the first turn and ending as a -5 penalty on the final turn.*[See: Bugs]*

## Bugs

- There is a brief instant where each stage of the Absorbed Intellect condition overlaps with the next, causing both Intelligence penalties to apply at the same time and causing a creature to become [Atrophied](../../conditions/atrophied.md) if its Intelligence becomes 0 in that brief instant. For example, a creature with 9 Intelligence becomes Atrophied when [Absorbed Intellect (Stage 4)](../../conditions/absorbed-intellect-stage-4.md) becomes [Absorbed Intellect (Stage 5)](../../conditions/absorbed-intellect-stage-5.md).
