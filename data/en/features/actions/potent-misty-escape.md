---
id: potent-misty-escape
title_en: Potent Misty Escape
section: features/actions
source_url: https://bg3.wiki/wiki/Potent_Misty_Escape
source_revision: 421925
source_lastmod: '2026-11-28T13:28:04Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bugs
uids:
- Shout_LOW_MistyEscape_Vampire_Cazador_Tactician
properties:
  Cost: Bonus Action
  Details:
  - 'Range: Self'
  - 'Recharge: Per turn'
  - 'Duration: 1 turn'
---

# Potent Misty Escape

> This article is about the action used by Cazador Szarr on Tactician difficulty. For the version used on Balanced difficulty, see [Misty Escape (Cazador Szarr)](misty-escape-cazador-szarr.md). For other uses, see [Misty Escape (disambiguation)](../../disambiguation/misty-escape-disambiguation.md).

**Potent Misty Escape** is a class action available to [Cazador Szarr](../../creatures/cazador-szarr.md) on [Tactician](../../core-rules/difficulty.md) difficulty only. It allows him to transform into a cloud which is immune to non-magical physical damage and resistant to magical damage. While in Mist Form, Cazador is [Ethereal](../passive/ethereal.md) and he may blind and deal Necrotic damage to nearby enemies.

## Description

Transform into a tiny mist cloud. It can't fall, and fits through small openings. It is very hard to damage. Foes within 4 m (13 ft) of the cloud may be [Blinded](../../conditions/blinded.md) and take 3d6 [Necrotic](../../core-rules/damage-types/necrotic.md) at the start of Cazador's turn.

The cloud has [Advantage](../../core-rules/advantage.md) on Constitution, Dexterity, and Strength [Saving Throws](../../core-rules/saving-throws.md).

While transformed, you won't be able to attack, cast spells, or talk.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: Per turn
  - Duration: 1 turn

## Technical details

UID

`Shout_LOW_MistyEscape_Vampire_Cazador_Tactician`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Potent Mist Form

**[Potent Mist Form](../../conditions/potent-mist-form.md)**

Duration: 1 turn

- Transformed into a cloud of mist, now immune to all non-magical damage and resistant to magical damage.
- Possibly [Blind](../../conditions/blinded.md) foes within 4 m (13 ft) and inflict 3d6 [Necrotic](../../core-rules/damage-types/necrotic.md) at the start of their turn.
- Cannot take [reactions](../../core-rules/resources.md).
- This condition is removed by sunlight.

### Creature: Gaseous Form (creature)

| [STR](../../core-rules/abilities/strength.md) **10** | [DEX](../../core-rules/abilities/dexterity.md) **10** | [CON](../../core-rules/abilities/constitution.md) **10** |
|---|---|---|
| Armour Class | Armour Class | 10 |
| Size | Size | Tiny |

- **[Dismiss Gaseous Form](dismiss-gaseous-form.md)**: Dismiss your gaseous shape and turn back into your original form.

- **[Fly](fly-class-action.md) (Movement Speed (Half cost))**: Fly to a target position

- **[Ethereal](../passive/ethereal.md)**: Affected entity is incorporeal and can't be [Shoved](shove.md), [Thrown](throw.md), or used as an [Improvised Melee Weapon](improvised-melee-weapon.md)

## How to learn

Used by creatures: [Cazador Szarr](../../creatures/cazador-szarr.md)

## Notes

- Cazador cannot use this ability while:
  - he has an available action point
  - he is in sunlight from [Daylight](../../spells/level-3/daylight.md) or [Lathander's Light](../passive/lathanders-light.md)
  - he has ascended into a [Sinister Lord](../../conditions/sinister-lord.md)
- This ability was added in Patch 6.

## Bugs

- Contray to the description, creatures affected by [Miasmic Mists Aura](../../conditions/miasmic-mists-aura.md) are always [Blinded](../../conditions/blinded.md) as there is no associated saving throw to prevent it.
