---
id: multiattack-cave-bear-wild-shape
title_en: Multiattack (Cave Bear Wild Shape)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Cave_Bear_Wild_Shape)
source_revision: 421146
source_lastmod: '2026-11-28T13:26:34Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Slashing damage
- Sources of Piercing damage
uids:
- Target_GOB_WolfPens_HalsinMultiAttack_Bear
properties:
  Cost: Action
  'Damage: 3~20 + modifiers': 2d6 + Strength modifier Slashing + 1d8 + Strength modifier Piercing
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Per combat'
---

# Multiattack (Cave Bear Wild Shape)

> This article is about the Multiattack action available in Wild Shape: Cave Bear. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is an attack available in [Wild Shape: Cave Bear](wild-shape-cave-bear.md) form. It consists of two rapid claw swipes.

## Description

Aim multiple attacks at a target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~20 + modifiers**: 2d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 1d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per combat

## At higher levels

- At level 4, the first attack deals an additional 1d4 [Slashing](../../core-rules/damage-types/slashing.md) damage.
- At level 8, this additional damage becomes 1d6 [Slashing](../../core-rules/damage-types/slashing.md).
- At level 12, this additional damage becomes 1d8 [Slashing](../../core-rules/damage-types/slashing.md).

## Technical details

UID

`Target_GOB_WolfPens_HalsinMultiAttack_Bear`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Wild Shape: Cave Bear](wild-shape-cave-bear.md)

## Notes

- Unlike other wild shapes, the additional damage scaled with level does not appear in the interface. However, the combat logs show that an additional damage die is added, same as the normal bear form. However, only the first attack receives this bonus damage.
