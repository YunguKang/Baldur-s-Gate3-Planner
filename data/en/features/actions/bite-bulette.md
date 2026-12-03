---
id: bite-bulette
title_en: Bite (Bulette)
section: features/actions
source_url: https://bg3.wiki/wiki/Bite_(Bulette)
source_revision: 440441
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Actions
- Sources of Piercing damage
- Actions that push or pull
uids:
- Target_Bite_Bulette
properties:
  Cost: Action
  'Damage: 4~48 + modifiers': 4d12 + Strength modifier Piercing
  Details:
  - Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Pushes: 1.5 m (5 ft)'
---

# Bite (Bulette)

> This article is about the variant of Bite used by Bulettes. For other uses, see [Bite (disambiguation)](https://bg3.wiki/wiki/Bite_(disambiguation)).

**Bite** is an action available to [bulettes](../../races/bulette.md) that lets them deal piercing damage, apply [Acid](../../conditions/acid-condition.md), and knock targets back.

## Description

Bite a target and possibly push it back 1.5 m (5 ft).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~48 + modifiers**: 4d12 + [Strength modifier](../../core-rules/abilities/strength.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Pushes: 1.5 m (5 ft)

## Technical details

UID

`Target_Bite_Bulette`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Acid

**[Acid](../../conditions/acid-condition.md)**

Duration: 3 turns

- Reduces [Armour Class](../../core-rules/armour-class.md) by 2.

## How to learn

Used by creatures: [Bulette (creature)](../../creatures/bulette-creature.md)

## Notes

- While the phrasing of the description says this attack "possibly" pushes targets back, there is no saving throw for this effect; unless the size category of the target is more than [Large](https://bg3.wiki/wiki/Large), it will be pushed when this attack hits.
