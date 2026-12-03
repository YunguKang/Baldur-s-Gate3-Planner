---
id: static-overdrive
title_en: Static Overdrive
section: features/actions
source_url: https://bg3.wiki/wiki/Static_Overdrive
source_revision: 432448
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Sources of Lightning damage
- Bugs
uids:
- Shout_StaticOverdrive_Automaton
properties:
  Cost: Bonus Action
  'Damage: 2~16': 2d8 Lightning (To non-constructs)
  Details:
  - 'Range: Self'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Recharge: Per turn'
  - 'Duration: 2 turns'
---

# Static Overdrive

**Static Overdrive** is a class action available to [Bernard](../../creatures/bernard.md) that buffs his allies and hurts his enemies with [Lightning](../../core-rules/damage-types/lightning.md) damage. It also enables him to use his [Multiattack](multiattack-bernard.md).

## Description

Emanate a static discharge that buffs nearby constructs and hurts all others.

Nearby constructs deal an additional 2d4 [Lightning](../../core-rules/damage-types/lightning.md) to weapon attacks. All others take 2d8 [Lightning](../../core-rules/damage-types/lightning.md) per turn and can't take reactions.

When the condition ends, become [Stunned](../../conditions/stunned.md) for 2 turns.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 2~16**: 2d8 [Lightning](../../core-rules/damage-types/lightning.md) (To non-constructs)
- **Details**
  - Range: Self
  - AoE: 6 m (20 ft) Radius
  - Recharge: Per turn
  - Duration: 2 turns

## Technical details

UID

`Shout_StaticOverdrive_Automaton`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md)

## Grants:

- [Multiattack](multiattack-bernard.md)

## Condition: Static Discharge Aura

**[Static Discharge Aura](../../conditions/static-discharge-aura.md)**

Duration: 2 turns

- All constructs near Bernard deal an additional 2d4 [Lightning](../../core-rules/damage-types/lightning.md) to weapon attacks. All others take 2d8 [Lightning](../../core-rules/damage-types/lightning.md) each turn.

- When the condition ends, Bernard is [Stunned](../../conditions/stunned.md) for 2 turns.

## Condition: Static Discharge: Supercharge

**[Static Discharge: Supercharge](../../conditions/static-discharge-supercharge.md)**

Duration: 2 turns

- Standing near a statically charged Bernard. Deals an additional 2d4 [Lightning](../../core-rules/damage-types/lightning.md).

## Condition: Stunned

**[Stunned](../../conditions/stunned.md)**

Duration: 2 turns

- Affected creatures cannot move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Affected creatures automatically fail [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by [Freedom of Movement](../../spells/level-4/freedom-of-movement.md), [Greater Restoration](../../spells/level-5/greater-restoration.md), [Unshackling Strike](unshackling-strike.md).
- Attack Rolls against affected creatures have [Advantage](../../core-rules/advantage.md).
- Breaks [Concentration](../../core-rules/concentration.md) of target when applied

## How to learn

Used by creatures: [Bernard](../../creatures/bernard.md)

## Notes

- The [Elixir of Lightning Resistance](../../items/consumables/elixir-of-lightning-resistance.md) grants immunity to the damage from the aura. Any other source of [resistance](../../core-rules/resistances.md) of [Lightning](../../core-rules/damage-types/lightning.md) damage simply halves the damage as normal.
- As of Patch 5, Static Discharge Aura/Supercharge lasts 2 turns instead of 3.

## Bugs

- The in-game tooltip lists the damage bonus granted to nearby constructs as 1d6 + 2 [Lightning](../../core-rules/damage-types/lightning.md), but it is 2d4 [Lightning](../../core-rules/damage-types/lightning.md) instead.
- The damage dealt to nearby non-constructs each turn is 1d10 [Lightning](../../core-rules/damage-types/lightning.md).
