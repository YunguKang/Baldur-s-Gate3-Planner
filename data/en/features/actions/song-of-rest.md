---
id: song-of-rest
title_en: Song of Rest
section: features/actions
source_url: https://bg3.wiki/wiki/Song_of_Rest
source_revision: 393907
source_lastmod: '2026-11-28T13:23:27Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
- Resource replenishing actions
uids:
- Shout_SongOfRest
properties:
  Cost: Action
  Details: 'Recharge: Long rest'
---

# Song of Rest

**Song of Rest** is an action available to [bards](../../classes/bard.md) at level 2. This ability allows the bard to rejuvenate their party as if they took a [Short Rest](../../core-rules/resting.md). It is usable once per [Long Rest](../../core-rules/resting.md).

## Description

Use your craft to soothe. You and your allies are revitalised as though you had taken a [Short Rest](../../core-rules/resting.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**: Recharge: [Long rest](../../core-rules/resting.md)

## Technical details

UID

`Shout_SongOfRest`

Spell flags

[HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md)

## How to learn

Classes:

- Class level 2: [Bard](../../classes/bard.md)

## Notes

- This action can only be used in situations when it is possible to use a normal short rest. In particular, it is not available if any party member is engaged in combat.
- This ability refreshes when using the [Restoration Pod](../../world/restoration.md) in the [Mind Flayer Colony](../../locations/mind-flayer-colony.md), unlike 'normal' short rests, which do not refresh.
- This ability is quite different from the tabletop version. That version instead lets bards help themselves and their allies to regain more hit points during short rests, increasing the amount by between 1d6 and 1d12, depending on the bard's level, as long as any amount of Hit Dice are spent.
- As of Patch 5, silenced characters cannot use this action.

## Bugs

- This action incorrectly recharges whenever the party fast travels to a different region (i.e., whenever the dialog box for confirming travel to a different region appears), allowing for unlimited short rests.
