---
id: subsume-shadow
title_en: Subsume Shadow
section: features/actions
source_url: https://bg3.wiki/wiki/Subsume_Shadow
source_revision: 449348
source_lastmod: '2026-11-28T13:27:45Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bugs
uids:
- Shout_SHA_Justiciar_UmbralFury
- Shout_LOW_HouseOfGrief_UmbralFury
properties:
  Cost: Bonus Action
  Details:
  - 'Range: Self'
  - 'AoE: 14 m (47 ft) Radius'
---

# Subsume Shadow

**Subsume Shadow** is an action used by [Justiciar Crusaders](../../creatures/justiciar-crusader.md). This action imbues the caster's form with shadow itself, making them terrifyingly stronger.

## Description

The Justiciar assumes their [Umbral Form](../../conditions/umbral-form.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - AoE: 14 m (47 ft) Radius

## Technical details

UIDs

`Shout_SHA_Justiciar_UmbralFury`

Version used by the undead Justiciar Crusader in the Gauntlet of Shar

`Shout_LOW_HouseOfGrief_UmbralFury`

Version used by Justiciar Crusaders in the House of Grief

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Umbral Form

**[Umbral Form](../../conditions/umbral-form.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- On a hit, the affected entity deals an additional 1d8 [Necrotic](../../core-rules/damage-types/necrotic.md). It is [Immune](../../core-rules/resistances.md) to non-magical damage, and can make an additional melee attack each turn. It cannot cast spells while maintaining this form.

## How to learn

Used by creatures: [Justiciar Crusader](../../creatures/justiciar-crusader.md), [Justiciar Crusader Owltalon](https://bg3.wiki/wiki/Justiciar_Crusader_Owltalon), and [Justiciar Crusader Nightmist](https://bg3.wiki/wiki/Justiciar_Crusader_Nightmist)

## Notes

- This action extinguishes [Burning](../../conditions/burning.md) objects such as torches in the 14 m (47 ft) area of effect. The primary [Umbral Form](../../conditions/umbral-form.md) effect is *not* applied in an area and only affects the caster.
- Targets affected by [Call of the Dark Lady](../../conditions/call-of-the-dark-lady.md) take an additional 4 [Necrotic](../../core-rules/damage-types/necrotic.md) damage when hit by Justiciar Crusaders in [Umbral Form](../../conditions/umbral-form.md).

## Bugs

- Due to a misconfigured `TooltipStatusApply` field, the tooltip for this ability erroneously states "1 Turn".
