---
id: beak-attack-dire-raven
title_en: Beak Attack (Dire Raven)
section: features/actions
source_url: https://bg3.wiki/wiki/Beak_Attack_(Dire_Raven)
source_revision: 416350
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Piercing damage
uids:
- Target_Beak_Raven_Summon
properties:
  Cost: Action
  'Damage: 2~8 + modifiers': 2d4 + Dexterity modifier Piercing
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Beak Attack (Dire Raven)

> For other versions of Beak Attack, see [Beak Attack (disambiguation)](https://bg3.wiki/wiki/Beak_Attack_(disambiguation)).

**Beak Attack** is the basic attack available to dire ravens including [Dire Raven Companion](dire-raven-companion.md) or [Wild Shape: Dire Raven](wild-shape-dire-raven.md) form. It is a melee attack that does [Piercing](../../core-rules/damage-types/piercing.md) damage which scales with the raven's level.

## Description

Peck at a target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~8 + modifiers**: 2d4 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## At higher levels

This attack deals scaling bonus damage at higher levels:

- +1d4 [Piercing](../../core-rules/damage-types/piercing.md) at level 4
- +1d6 [Piercing](../../core-rules/damage-types/piercing.md) at level 8
- +1d8 [Piercing](../../core-rules/damage-types/piercing.md) at level 12

## Technical details

UID

`Target_Beak_Raven_Summon`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Corvus](../../creatures/corvus.md), [Corvus Major](../../creatures/corvus-major.md), [Corvus Celer](../../creatures/corvus-celer.md), [Murderous Crow](../../creatures/murderous-crow.md), and [Wild Shape: Dire Raven](wild-shape-dire-raven.md)

## Notes

- In [Wild Shape: Dire Raven](wild-shape-dire-raven.md) form, this attack gains an additional attack bonus from Strength modifier with [Tavern Brawler](../passive/tavern-brawler.md) feat even though the normal attack bonus is determined by Dexterity modifier.
- Beast Master companions' levels increase in discrete steps at levels 5, 7, and 11 so it will not receive the level 4 bonus damage until level 5 ([Corvus Major](../../creatures/corvus-major.md)) or the level 8 bonus damage until level 11 ([Corvus Celer](../../creatures/corvus-celer.md)). It will never receive the level 12 damage upgrade.
- This attack does non-magical damage except for [Circle of the Moon](../../classes/subclasses/circle-of-the-moon.md) wild shaped druids with [Primal Strike](../passive/primal-strike.md).
