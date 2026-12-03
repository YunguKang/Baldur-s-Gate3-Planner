---
id: charge-minotaur
title_en: Charge (Minotaur)
section: features/actions
source_url: https://bg3.wiki/wiki/Charge_(Minotaur)
source_revision: 416999
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Strength saving throws
- Actions
- Movement-expending actions
- Sources of Piercing damage
- Actions that push or pull
- Rush actions
uids:
- Rush_Charge_Minotaur
- Rush_Charge_Minotaur_Ally
properties:
  Cost: Action + Movement Speed
  'Damage: 8~36': 4d8 + 4 Piercing
  Details:
  - Attack Roll
  - STR Save (DC 14)
  - 'AoE: 12 m (40 ft) Line'
  - 'Pushes: 2 m (7 ft)'
  - 'Recharge: Per turn'
---

# Charge (Minotaur)

> See also: [Charge (disambiguation)](../../disambiguation/charge-disambiguation.md)

**Charge** is a class action available to [Minotaurs](../../creatures/minotaur.md) that allows them to charge forward, push foes and leave them [Prone](../../conditions/prone.md).

## Description

Charge forward, attacking all enemies in the way, pushing them back 2 m (7 ft) and possibly knocking them [Prone](../../conditions/prone.md).

Doesn't provoke Opportunity Attacks.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Movement Speed](../../core-rules/resources.md)
- **Damage: 8~36**: 4d8 + 4 [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)
  - AoE: 12 m (40 ft) Line
  - Pushes: 2 m (7 ft)
  - Recharge: Per turn

## Technical details

UIDs

`Rush_Charge_Minotaur`

`Rush_Charge_Minotaur_Ally`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Minotaur](../../creatures/minotaur.md)

## Notes

- This charge has a minimum range of 4.5 m (15 ft) so at closer ranges, a minotaur will use its weaker [Gore](gore-minotaur.md) attack.
