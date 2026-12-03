---
id: stage-fright
title_en: Stage Fright
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Stage_Fright
source_revision: 407963
source_lastmod: '2026-11-28T13:23:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Sources of Psychic damage
- Illithid Powers
uids:
- Target_StageFright
properties:
  Cost: Action
  'Damage: 2~12': 2d6 Psychic (Per missed attack)
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Targets: All enemies in the radius'
  - 'Recharge: Short rest'
---

# Stage Fright

**Stage Fright** is an action and [illithid power](illithid-powers.md). This ability allows the character to inflict a fear of failure on their enemies, causing them to miss more often and take psychic damage.

## Description

Your targets have [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and take 2~12 [Psychic](../../core-rules/damage-types/psychic.md) damage each time they miss.

Targets overcome their Stage Fright early when they succeed on an Attack Roll.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12**: 2d6 [Psychic](../../core-rules/damage-types/psychic.md) (Per missed attack)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)
  - AoE: 6 m (20 ft) Radius
  - Targets: All enemies in the radius
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Target_StageFright`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Stage Fright

**[Stage Fright](../../conditions/stage-fright-condition.md)**

Duration: 3 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Creature has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md)
- Takes 2d6 [Psychic](../../core-rules/damage-types/psychic.md) damage each time they miss an Attack Roll
- Removed upon succeeding on an Attack Roll

## How to learn

Used by creatures: [Illithid](../../races/mind-flayer.md) and [Full-illithid](../../races/full-illithid.md)

Other ways to learn:

- Unlock from the [illithid power](illithid-powers.md) skill tree with a [Mind Flayer Parasite Specimen](../../items/consumables/mind-flayer-parasite-specimen.md) after obtaining the following:
  - [Psionic Overload](psionic-overload.md)
- Unlocked automatically after becoming a Full-Illithid

## Notes

- In [Early Access](../../meta/early-access.md) this ability was specific to [Bards](../../classes/bard.md)
