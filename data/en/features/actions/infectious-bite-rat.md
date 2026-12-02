---
id: infectious-bite-rat
title_en: Infectious Bite (Rat)
section: features/actions
source_url: https://bg3.wiki/wiki/Infectious_Bite_(Rat)
source_revision: 419737
source_lastmod: '2026-11-28T13:25:29Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Actions
- Sources of Piercing damage
uids:
- Target_Bite_Rat_Summon
- Target_Bite_Rat_Cranium
properties:
  Cost: Action
  'Damage: 1': 1 Piercing
  Details:
  - Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Infectious Bite (Rat)

> This article is about the version of the attack used by rats. For the version used by Beast Master wolves, see [Infectious Bite (Wolf Companion)](https://bg3.wiki/wiki/Infectious_Bite_(Wolf_Companion)).

**Infectious Bite** is a [Find Familiar: Rat](https://bg3.wiki/wiki/Find_Familiar:_Rat) action that deals piercing damage and potentially infects its target.

## Description

Bite a creature and [Infect](https://bg3.wiki/wiki/Infected) it.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1**: 1 [Piercing](https://bg3.wiki/wiki/Piercing)
- **Details**
  - [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)

## Technical details

UIDs

`Target_Bite_Rat_Summon`

Version used by rat familiars; condition lasts 10 turns

`Target_Bite_Rat_Cranium`

Version used by cranium rats; condition lasts until long rest

Spell flags

[IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Infected

**[Infected](https://bg3.wiki/wiki/Infected)**

Duration: 10 turns

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on Constitution [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), and [Constitution](https://bg3.wiki/wiki/Constitution) is reduced by 1.

## How to learn

Used by creatures: [Conjured Rat](https://bg3.wiki/wiki/Conjured_Rat) and [Cranium Rat](https://bg3.wiki/wiki/Cranium_Rat)

## Notes

- For the Cranium Rat variant of this attack, Infected lasts until long rest.
- This attack does not receive the appropriate bonuses for high Strength, and will be stuck at doing 1 damage no matter the Strength of the rat.
