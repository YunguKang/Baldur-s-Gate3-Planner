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

> This article is about the upgraded full-illithid power. For the base partial-illithid version, see [Absorb Intellect](absorb-intellect.md).

**Synaptic Consumption** is an action and [illithid power](illithid-powers.md) available to [Full-Illithids](https://bg3.wiki/wiki/Full-Illithid). This action allows a full-illithid to heal over time by sapping a target's [ability scores](../../core-rules/abilities.md). Initially, the ability score reduction is -5 and the healing amount is 2d10 [Hit Points](../../core-rules/hit-points.md), but this effect grows more potent over 5 turns. On each subsequent turn, the target's ability scores are reduced by a further -1 and the healing amount increases by 2d10 [Hit Points](../../core-rules/hit-points.md). On the fifth turn, the target is knocked prone.

## Description

Devour your foe, lowering all of their [Ability Scores](../../core-rules/abilities.md) initially by 5, and by 1 each subsequent turn. Additionally, you regain 2~20 [Hit Points](../../core-rules/hit-points.md) per turn. This lasts for 5 turns, after which the target is left [Prone](../../conditions/prone.md)

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Healing: 30~300**: 2d10 [Healing](../../core-rules/healing.md) (On initial application)+ 4d10 [Healing](../../core-rules/healing.md) (After 1 turn)+ 6d10 [Healing](../../core-rules/healing.md) (After 2 turns)+ 8d10 [Healing](../../core-rules/healing.md) (After 3 turn)+ 10d10 [Healing](../../core-rules/healing.md) (After 4 turns)
- **Details**
  - [INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 9 m (30 ft)
  - Duration: 5 turns

## Technical details

UID

`Target_MF_AbsorbIntellect`

Spell flags

CannotTargetItems, CannotTargetTerrain, DisableBlood, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), Wildshape

## Condition: Absolute Consumption (stage 1)

**[Absolute Consumption](../../conditions/absolute-consumption-stage-1.md)**

Duration: 1 turn

[INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- All of the creature's abilities are reduced by 5. When this effect ends, it drops [Prone](../../conditions/prone.md)
- Regain 2d10 [Hit Points](../../core-rules/hit-points.md)

## How to learn

Used by creatures: [Full-Illithid](https://bg3.wiki/wiki/Full-Illithid)

## Notes

- This action is obtained automatically after becoming a [full-illithid](../../races/full-illithid.md).
- The condition Absolute Consumption is lost and regained each round after an initial failed saving throw. Every turn of the effect, the ability score reduction increases by 1, starting as a -5 penalty on the first turn and ending as a -9 penalty on the final turn.
- Similar to [Absorb Intellect](absorb-intellect.md), the healing amount increases by 2d10 [Hit Points](../../core-rules/hit-points.md) each turn.
