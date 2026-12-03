---
id: a-coven-of-hags
title_en: A Coven of Hags
section: features/actions
source_url: https://bg3.wiki/wiki/A_Coven_of_Hags
source_revision: 282444
source_lastmod: '2026-11-28T13:27:49Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
uids:
- Shout_HAG_SpawnDoubles_Phase2
- Shout_LOW_Hag_SpawnDoubles_Phase4
properties:
  Cost: Action
  Details: 'Recharge: Per combat'
---

# A Coven of Hags

This action creates illusory copies of [Auntie Ethel](../../creatures/auntie-ethel.md) around the arena, while shrouding the original in [Invisibility](../../disambiguation/invisibility-disambiguation.md),

## Description

You'll never find your Auntie Ethel.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**: Recharge: Per combat

## Technical details

UIDs

`Shout_HAG_SpawnDoubles_Phase2`

Version used in Act 1

`Shout_LOW_Hag_SpawnDoubles_Phase4`

Version used in Act 3

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## How to learn

Used by creatures: [Auntie Ethel](../../creatures/auntie-ethel.md)

## Notes

- Summons between two and five copies of [Auntie Ethel](../../creatures/auntie-ethel.md). All "Ethels" obtain the condition [Hag's Trickery](../../conditions/hags-trickery.md). The original Ethel's location is randomized as well.
- Auntie Ethel will lose all conditions other than [Hag's Trickery](../../conditions/hags-trickery.md) and gain [Invisible](../../conditions/invisible.md) for 2 turns.
- An illusory copy of Ethel disappears after a single instance of damage. The original Ethel will only lose [Hag's Trickery](../../conditions/hags-trickery.md). Any undamaged illusory copies will continue to exist after the original Ethel has been discovered.
