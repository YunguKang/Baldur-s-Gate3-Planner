---
id: lunging-bite
title_en: Lunging Bite
section: features/actions
source_url: https://bg3.wiki/wiki/Lunging_Bite
source_revision: 420664
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Strength saving throws
- Actions
- Sources of Piercing damage
uids:
- Target_Bite_Wolf_Summon
properties:
  Cost: Action
  'Damage: 1~4 + modifiers': 1d4 + Dexterity modifier Piercing
  Details:
  - Attack Roll
  - STR Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Lunging Bite

**Lunging Bite** is a [Wolf Companion](wolf-companion.md) action. Wolves use this ability to rush toward enemies and bite them to deal piercing damage as well as knock them prone.

## Description

Lunge at a target to bite it and possibly knock it [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~4 + modifiers**: 1d4 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Bite_Wolf_Summon`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Lupus](../../creatures/lupus.md), [Lupus Major](../../creatures/lupus-major.md), and [Lupus Optumus](../../creatures/lupus-optumus.md)

## Notes

- The "spell casting" ability used for the [Wolf Companion](wolf-companion.md)'s spell save DC is [Dexterity](../../core-rules/abilities/dexterity.md), so the DC of this attack is 10, 13, or 16 at levels 3, 5, or 11 respectively.
