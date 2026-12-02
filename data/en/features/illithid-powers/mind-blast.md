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

**Mind Blast** is an [illithid power](https://bg3.wiki/wiki/Illithid_powers) and [mind flayer](https://bg3.wiki/wiki/Mind_flayer) ability which creates a cone of psychic energy that damages and stuns all targets in a cone.

## Description

Spew forth a conical wave of psychic energy and possibly [Stun](https://bg3.wiki/wiki/Stunned) targets within.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 4~32 + modifiers**: 4d8 + [Spellcasting modifier](https://bg3.wiki/wiki/Spells#Spellcasting_ability) [Psychic](https://bg3.wiki/wiki/Psychic)
- **Details**
  - [INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - AoE: 14 m (47 ft) Cone
  - Targets: All non-allied creatures in the cone
  - Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest)

## Technical details

UIDs

`Zone_TAD_MindBlast`

Partial illithid version with once-per-rest cooldown

`Zone_MF_MindBlast`

Full illithid version with once-per-turn cooldown

`Zone_MindBlast_MindFlayer`

NPC version without a cooldown

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Stunned

**[Stunned](https://bg3.wiki/wiki/Stunned)**

Duration: 1 turn

[INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected creatures cannot move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction).
- Affected creatures automatically fail [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by [Freedom of Movement](https://bg3.wiki/wiki/Freedom_of_Movement), [Greater Restoration](https://bg3.wiki/wiki/Greater_Restoration), [Unshackling Strike](https://bg3.wiki/wiki/Unshackling_Strike).
- Attack Rolls against affected creatures have [Advantage](https://bg3.wiki/wiki/Advantage).
- Breaks [Concentration](https://bg3.wiki/wiki/Concentration) of target when applied

## How to learn

Used by creatures: [Mind flayer](https://bg3.wiki/wiki/Mind_flayer), [Illithid Arcanist](https://bg3.wiki/wiki/Illithid_Arcanist), and [Partial-illithid](https://bg3.wiki/wiki/Partial-illithid)

Other ways to learn:

- After becoming a partial-illithid, unlock from the [illithid power](https://bg3.wiki/wiki/Illithid_powers) skill tree with a [Mind Flayer Parasite Specimen](https://bg3.wiki/wiki/Mind_Flayer_Parasite_Specimen).

## Notes

- The [Full-Illithid](https://bg3.wiki/wiki/Full-Illithid) variant is usable once per turn rather than once per long rest.
