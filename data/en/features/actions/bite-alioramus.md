---
id: bite-alioramus
title_en: Bite (Alioramus)
section: features/actions
source_url: https://bg3.wiki/wiki/Bite_(Alioramus)
source_revision: 416465
source_lastmod: '2026-11-28T13:27:45Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Damage Rider As Source
- Class actions
- Constitution saving throws
- Actions
- Sources of Piercing damage
uids:
- Target_Bite_Alioramus
properties:
  Cost: Action
  'Damage: 2~8 + modifiers': 2d4 + Strength or Dexterity modifier Piercing
  Details:
  - Attack Roll
  - CON Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Bite (Alioramus)

> This article is about the variant of Bite used by Alioramus. For other uses, see [Bite (disambiguation)](https://bg3.wiki/wiki/Bite_(disambiguation)).

**Bite** is the basic attack available to [Alioramus](../../creatures/chult-alioramus.md) and [Alioramus Colossa](../../creatures/chult-alioramus-colossa.md) which can inflict [Bleeding](../../conditions/bleeding.md) and [Gaping Wounds](../../conditions/gaping-wounds.md).

## Description

Bite a target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~8 + modifiers**: 2d4 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Bite_Alioramus`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 2 turns

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## Condition: Gaping Wounds

**[Gaping Wounds](../../conditions/gaping-wounds.md)**

Duration: 2 turns

- Successful attacks against the creature deal an additional 2 [Piercing](../../core-rules/damage-types/piercing.md) damage.
- Removed by healing.

## How to learn

Used by creatures: [Chult Alioramus](../../creatures/chult-alioramus.md) and [Chult Alioramus Colossa](../../creatures/chult-alioramus-colossa.md)
