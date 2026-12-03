---
id: rend-vision-dire-raven
title_en: Rend Vision (Dire Raven)
section: features/actions
source_url: https://bg3.wiki/wiki/Rend_Vision_(Dire_Raven)
source_revision: 422287
source_lastmod: '2026-11-28T13:25:29Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Piercing damage
uids:
- Target_RendVision_Raven_Summon
properties:
  Cost: Action
  'Damage: 1~6 + modifiers': 1d6 + Dexterity modifier Piercing
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Rend Vision (Dire Raven)

> This article is about the attack used by Dire Ravens. For the other versions, see [Rend Vision (disambiguation)](../../disambiguation/rend-vision-disambiguation.md).

**Rend Vision** is an attack available to Dire Ravens including [Beast Master's](../../classes/subclasses/beast-master.md) [Dire Raven Companion](dire-raven-companion.md) or [druids](../../classes/druid.md) in [Wild Shape: Dire Raven](wild-shape-dire-raven.md) form. It is a melee attack that does [Piercing](../../core-rules/damage-types/piercing.md) damage which scales with the raven's level and blinds its target.

## Description

Attack a creature's eyes and [Blind](../../conditions/blinded.md) it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~6 + modifiers**: 1d6 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## At higher levels

This attack deals scaling bonus damage at higher levels:

- +1d4 [Piercing](../../core-rules/damage-types/piercing.md) at level 4 for druids or level 5 for Beast Master companions ([Corvus Major](../../creatures/corvus-major.md))
- +1d6 [Piercing](../../core-rules/damage-types/piercing.md) at level 8 for druids or level 11 for Beast Master companions ([Corvus Celer](../../creatures/corvus-celer.md))
- +1d8 [Piercing](../../core-rules/damage-types/piercing.md) at level 12 for druids

## Technical details

UID

`Target_RendVision_Raven_Summon`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Blinded

**[Blinded](../../conditions/blinded.md)**

Duration: 2 turns

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## How to learn

Used by creatures: [Corvus](../../creatures/corvus.md), [Corvus Celer](../../creatures/corvus-celer.md), [Corvus Major](../../creatures/corvus-major.md), [Polymorph: Dire Raven](polymorph-dire-raven.md), [Raven (white)](../../creatures/raven-white.md), and [Wild Shape: Dire Raven](wild-shape-dire-raven.md)

## Notes

- There is no [saving throw](../../core-rules/saving-throws.md) to avoid the [Blinded](../../conditions/blinded.md) effect. The attack merely needs to hit for the effect to be applied.
- In [Wild Shape: Dire Raven](wild-shape-dire-raven.md) form, this attack gains an additional attack bonus from Strength modifier with [Tavern Brawler](../passive/tavern-brawler.md) feat even though the normal attack bonus is determined by Dexterity modifier.
- Beast Master companions' levels increase in discrete steps at levels 5, 7, and 11 so it will not receive the level 4 bonus damage until level 5 ([Corvus Major](../../creatures/corvus-major.md)) or the level 8 bonus damage until level 11 ([Corvus Celer](../../creatures/corvus-celer.md)). It will never receive the level 12 damage upgrade.
