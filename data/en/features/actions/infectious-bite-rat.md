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

> This article is about the version of the attack used by rats. For the version used by Beast Master wolves, see [Infectious Bite (Wolf Companion)](infectious-bite-wolf-companion.md).

**Infectious Bite** is a [Find Familiar: Rat](../../spells/level-1/find-familiar-rat.md) action that deals piercing damage and potentially infects its target.

## Description

Bite a creature and [Infect](../../conditions/infected.md) it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1**: 1 [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UIDs

`Target_Bite_Rat_Summon`

Version used by rat familiars; condition lasts 10 turns

`Target_Bite_Rat_Cranium`

Version used by cranium rats; condition lasts until long rest

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Infected

**[Infected](../../conditions/infected.md)**

Duration: 10 turns

- Has [Disadvantage](../../core-rules/advantage.md) on Constitution [Saving Throws](../../core-rules/saving-throws.md), and [Constitution](../../core-rules/abilities/constitution.md) is reduced by 1.

## How to learn

Used by creatures: [Conjured Rat](../../creatures/conjured-rat.md) and [Cranium Rat](../../creatures/cranium-rat.md)

## Notes

- For the Cranium Rat variant of this attack, Infected lasts until long rest.
- This attack does not receive the appropriate bonuses for high Strength, and will be stuck at doing 1 damage no matter the Strength of the rat.
