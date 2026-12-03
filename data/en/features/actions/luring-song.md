---
id: luring-song
title_en: Luring Song
section: features/actions
source_url: https://bg3.wiki/wiki/Luring_Song
source_revision: 441046
source_lastmod: '2026-11-28T13:27:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
uids:
- Shout_LuringSong_Harpy
properties:
  Details: 'AoE: 25 m (83 ft) Radius'
---

# Luring Song

**Luring Song** is a special class action available to the [Harpy (creature)](../../creatures/harpy-creature.md). Harpies use this ability to sing an enchanting song that attempts to lure enemies towards them every round that they are singing.

## Description

Charm nearby creatures with a magical melody to [Lure](../../conditions/lured.md) them to you.

## Properties

- **Details**: AoE: 25 m (83 ft) Radius

## Technical details

UID

`Shout_LuringSong_Harpy`

Spell flags

[HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsConcentration](../../spells/technical/isconcentration-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Singing

**[Singing](../../conditions/singing.md)**

Duration: Until [long rest](../../core-rules/resting.md)

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- The harpy [Lures](../../conditions/luring-song-condition.md) nearby creatures with a magical melody.
- The song ends if she is incapacitated or loses concentration.

## How to learn

Used by creatures: [Harpy](../../races/harpy.md)

## Notes

- Creatures with the [Calmed](https://bg3.wiki/wiki/Calmed_(condition)) condition (e.g. from [Calm Emotions](../../spells/level-2/calm-emotions.md)) are immune to this effect, though the game log will still show them rolling a saving throw against it, and the "Immune" text will only appear if the roll fails.
