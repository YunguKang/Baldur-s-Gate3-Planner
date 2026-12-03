---
id: cold-embrace
title_en: Cold Embrace
section: features/actions
source_url: https://bg3.wiki/wiki/Cold_Embrace
source_revision: 335580
source_lastmod: '2026-11-28T13:28:04Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Actions
- Sources of Slashing damage
- Sources of Cold damage
uids:
- Target_Claws_Apostle
properties:
  Cost: Action
  'Damage: 6~40 + modifiers': 2d8 + Strength or Dexterity modifier Slashing + 4d6 Cold
  Details:
  - Attack Roll
  - 'Range: 4 m (13 ft)'
---

# Cold Embrace

**Cold Embrace** is a class action used by the [Apostle of Myrkul](../../creatures/apostle-of-myrkul.md) which allows him to lash out and make a chilling melee attack.

## Description

Lash out with bone-cold hands.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~40 + modifiers**: 2d8 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 4d6 [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 4 m (13 ft)

## Technical details

UID

`Target_Claws_Apostle`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Chilled

**[Chilled](../../conditions/chilled.md)**

Duration: 3 turns

- Affected entity is [vulnerable](../../core-rules/resistances.md) to [Cold](../../core-rules/damage-types/cold.md) damage and [resistant](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage.
- Applying [Wet](../../conditions/wet.md) to a chilled entity will make it [Frozen](../../conditions/frozen.md) for Duration: 1 turn.

## How to learn

Used by creatures: [Apostle of Myrkul](../../creatures/apostle-of-myrkul.md)
