---
id: boon-of-the-unstoppable
title_en: Boon of the Unstoppable
section: features/actions
source_url: https://bg3.wiki/wiki/Boon_of_the_Unstoppable
source_revision: 370924
source_lastmod: '2026-11-28T13:27:35Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bugs
uids:
- Target_LOW_BhaalTemple_OrinBuff
- Target_LOW_BhaalTemple_OrinBuff_Hardcore
properties:
  Details: 'Range: 50 m (167 ft)'
---

# Boon of the Unstoppable

**Boon of the Unstoppable** is a special class action automatically used every turn by the [Boon of Bhaal](../../creatures/boon-of-bhaal.md). It gives Orin 7 stacks of [Unstoppable](../../conditions/unstoppable.md). This is increased to 12 on [Tactician](../../core-rules/difficulty.md) difficulty and above.

## Description

Bhaal suffuses you with terrible power, making you [Unstoppable](../../conditions/unstoppable.md).

## Properties

- **Details**: Range: 50 m (167 ft)

## Technical details

UIDs

`Target_LOW_BhaalTemple_OrinBuff`

Normal version that grants 7 stacks

`Target_LOW_BhaalTemple_OrinBuff_Hardcore`

Tactician version that grants 12 stacks

Spell flags

[IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), RangeIgnoreBlindness

## Condition: Unstoppable

**[Unstoppable](../../conditions/unstoppable.md)**

Duration: 7 turns

- Reduce the next damage taken by the entity to 1 and consumes one charge of Unstoppable. Unstoppable creatures cannot be moved by any external forces — mundane or magical.

## How to learn

Used by creatures: [Boon of Bhaal](../../creatures/boon-of-bhaal.md)

## Bugs

- When the Bhaal cultists chant their ritual to trigger this action, it applies a bugged status condition that displays as Unstoppable but lacks any actual damage reduction. For this reason, the first damage instance each round is not reduced to 1.
- Subsequent damage instances in the same round are properly reduced to 1 by the correct Unstoppable status condition.
