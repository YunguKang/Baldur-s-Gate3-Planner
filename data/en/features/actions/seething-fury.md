---
id: seething-fury
title_en: Seething Fury
section: features/actions
source_url: https://bg3.wiki/wiki/Seething_Fury
source_revision: 403316
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
uids:
- Shout_Fury_Gnoll_Boss
properties:
  Cost: Bonus Action
  Details:
  - 'Range: Self'
  - 'Recharge: Per combat'
---

# Seething Fury

**Seething Fury** is an action that allows some [Gnolls](../../races/gnoll.md) to descend into a frenzy. It will start as a [Seething Fury](../../conditions/seething-fury-condition.md) before growing into a [Festering Frenzy](../../conditions/festering-frenzy.md) after 2 turns (3 turns for Flind). Once this happens, Gnolls can finally use [Frenzied Fury](frenzied-fury.md) to unlock powerful multiattacks.

## Description

Let the rage build within you. Once it overflows, you'll be able to attack multiple times per turn.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: Per combat

## Technical details

UID

`Shout_Fury_Gnoll_Boss`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Grants:

- [Frenzied Fury](frenzied-fury.md)

## Condition: Seething Fury

**[Seething Fury](../../conditions/seething-fury-condition.md)**

Duration: 2 turns

- Rage brews within the gnoll. Once it gives in to its fury, it'll be able to attack multiple times per turn.

- This will evolve into [Festering Frenzy](../../conditions/festering-frenzy.md) and then [Frenzied Fury](../../conditions/frenzied-fury-condition.md), which will allow the gnoll to attack three times per turn.

## How to learn

Used by creatures: [Gnoll](../../races/gnoll.md)

## Notes

- This effect can be prevented or removed by [Calm Emotions](../../spells/level-2/calm-emotions.md) at any point in the sequence.
- Flind receives 3 turns of Seething Fury.
