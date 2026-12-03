---
id: misty-escape-cazador-szarr
title_en: Misty Escape (Cazador Szarr)
section: features/actions
source_url: https://bg3.wiki/wiki/Misty_Escape_(Cazador_Szarr)
source_revision: 421037
source_lastmod: '2026-11-28T13:28:06Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
uids:
- Shout_LOW_MistyEscape_Vampire_Cazador
properties:
  Cost: Bonus Action
  Details:
  - 'Range: Self'
  - 'Recharge: Per turn'
  - 'Duration: 1 turn'
---

# Misty Escape (Cazador Szarr)

> This article is about the action used by Cazador Szarr on Balanced difficulty. For the version used on Tactician difficulty, see [Potent Misty Escape](potent-misty-escape.md). For other uses, see [Misty Escape (disambiguation)](../../disambiguation/misty-escape-disambiguation.md).

**Misty Escape** is a class action available to [Cazador Szarr](../../creatures/cazador-szarr.md). It allows him to transform into a cloud which is immune to physical damage. While in Mist Form, Cazador is [Ethereal](../passive/ethereal.md).

## Description

Transform into a tiny mist cloud. It can't fall, and fits through small openings. It is very hard to damage.

The cloud has [Advantage](../../core-rules/advantage.md) on Constitution, Dexterity and Strength [Saving Throws](../../core-rules/saving-throws.md).

While transformed, you won't be able to attack, cast spells, or talk.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: Per turn
  - Duration: 1 turn

## Technical details

UID

`Shout_LOW_MistyEscape_Vampire_Cazador`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Mist Form

**[Mist Form](../../conditions/mist-form.md)**

Duration: 1 turn

- Transformed into a cloud of mist, now immune to all non-magical damage. This status is removed by sunlight.
- Cannot take [reactions](../../core-rules/resources.md).

### Creature: Gaseous Form (creature)

| [STR](../../core-rules/abilities/strength.md) **10** | [DEX](../../core-rules/abilities/dexterity.md) **10** | [CON](../../core-rules/abilities/constitution.md) **10** |
|---|---|---|
| Armour Class | Armour Class | 10 |
| Size | Size | Tiny |

- **[Dismiss Gaseous Form](dismiss-gaseous-form.md)**: Dismiss your gaseous shape and turn back into your original form.

- **[Fly](fly-class-action.md) (Movement Speed (Half cost))**: Fly to a target position

## How to learn

Used by creatures: [Cazador Szarr](../../creatures/cazador-szarr.md)

## Notes

- Cazador cannot use this action if:
  - he has an available action point
  - he is in sunlight such as from [Daylight](../../spells/level-3/daylight.md) or [Lathander's Light](../passive/lathanders-light.md)
  - he has ascended into a [Sinister Lord](../../conditions/sinister-lord.md)
