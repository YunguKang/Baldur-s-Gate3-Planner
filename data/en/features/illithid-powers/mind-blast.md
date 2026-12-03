---
id: mind-blast
title_en: Mind Blast
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Mind_Blast
source_revision: 439064
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Intelligence saving throws
- Actions
- Sources of Psychic damage
- Illithid Powers
uids:
- Zone_TAD_MindBlast
- Zone_MF_MindBlast
- Zone_MindBlast_MindFlayer
properties:
  Cost: Action
  'Damage: 4~32 + modifiers': 4d8 + Spellcasting modifier Psychic
  Details:
  - INT Save (Spell save DC)
  - 'AoE: 14 m (47 ft) Cone'
  - 'Targets: All non-allied creatures in the cone'
  - 'Recharge: Long rest'
---

# Mind Blast

**Mind Blast** is an [illithid power](illithid-powers.md) and [mind flayer](../../races/mind-flayer.md) ability which creates a cone of psychic energy that damages and stuns all targets in a cone.

## Description

Spew forth a conical wave of psychic energy and possibly [Stun](../../conditions/stunned.md) targets within.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~32 + modifiers**: 4d8 + [Spellcasting modifier](../../spells/spells.md) [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - [INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - AoE: 14 m (47 ft) Cone
  - Targets: All non-allied creatures in the cone
  - Recharge: [Long rest](../../core-rules/resting.md)

## Technical details

UIDs

`Zone_TAD_MindBlast`

Partial illithid version with once-per-rest cooldown

`Zone_MF_MindBlast`

Full illithid version with once-per-turn cooldown

`Zone_MindBlast_MindFlayer`

NPC version without a cooldown

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Stunned

**[Stunned](../../conditions/stunned.md)**

Duration: 1 turn

[INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected creatures cannot move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Affected creatures automatically fail [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by [Freedom of Movement](../../spells/level-4/freedom-of-movement.md), [Greater Restoration](../../spells/level-5/greater-restoration.md), [Unshackling Strike](../actions/unshackling-strike.md).
- Attack Rolls against affected creatures have [Advantage](../../core-rules/advantage.md).
- Breaks [Concentration](../../core-rules/concentration.md) of target when applied

## How to learn

Used by creatures: [Mind flayer](../../races/mind-flayer.md), [Illithid Arcanist](../../creatures/illithid-arcanist.md), and [Partial-illithid](../../races/partial-illithid.md)

Other ways to learn:

- After becoming a partial-illithid, unlock from the [illithid power](illithid-powers.md) skill tree with a [Mind Flayer Parasite Specimen](../../items/consumables/mind-flayer-parasite-specimen.md).

## Notes

- The [Full-Illithid](https://bg3.wiki/wiki/Full-Illithid) variant is usable once per turn rather than once per long rest.
