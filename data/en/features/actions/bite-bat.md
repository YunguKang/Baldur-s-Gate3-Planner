---
id: bite-bat
title_en: Bite (Bat)
section: features/actions
source_url: https://bg3.wiki/wiki/Bite_(Bat)
source_revision: 416468
source_lastmod: '2026-11-28T13:28:21Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Actions
- Sources of Piercing damage
- Bugs
uids:
- Target_Bite_Bat
properties:
  Cost: Action
  'Damage: 1~4 + modifiers': 1d4 + Dexterity modifier Piercing
  Details:
  - Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Bite (Bat)

> This article is about the variant of Bite used by bats. For other uses, see [Bite (disambiguation)](https://bg3.wiki/wiki/Bite_(disambiguation)).

**Bite** is the basic attack available to [bats](../../creatures/bat-creature.md).

## Description

Bite a target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~4 + modifiers**: 1d4 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Bite_Bat`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Bat](../../races/bat.md)

## Bugs

- The tooltip states this attack should apply two turns of a condition named "Weakening Infection", which is identical to [Infected](../../conditions/infected.md) but with -3 to Constitution. The attack lacks the necessary code to apply such a condition to a target.
