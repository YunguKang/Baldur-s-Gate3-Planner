---
id: thunderous-conversion
title_en: Thunderous Conversion
section: features/passive
source_url: https://bg3.wiki/wiki/Thunderous_Conversion
source_revision: 438463
source_lastmod: '2026-11-28T13:26:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Thunder_Reverberation_Gloves_Passive
properties:
  _: 'Recharge: Per attack'
---

# Thunderous Conversion

**Thunderous Conversion** is a passive feature that disorients the user's target whenever they deal thunder, lightning or radiant damage.

## Description

When the wearer deals [Thunder](../../core-rules/damage-types/thunder.md), [Lightning](../../core-rules/damage-types/lightning.md), or [Radiant](../../core-rules/damage-types/radiant.md) damage, inflict 2 turns of [Reverberation](../../conditions/reverberation.md) upon the target(s).

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Thunder_Reverberation_Gloves_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Reverberation

**[Reverberation](../../conditions/reverberation.md)**

Duration: 2 turns

- Affected entity has a -1 penalty to [Strength](../../core-rules/abilities/strength.md), [Dexterity](../../core-rules/abilities/dexterity.md), and [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md) per remaining turn.

- When the entity has 5 or more turns of Reverberation, it takes 1d4 [Thunder](../../core-rules/damage-types/thunder.md)[DRS](../../core-rules/damage-mechanics.md) damage and must succeed a [DC](../../core-rules/dice-rolls.md) 10 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) or fall [Prone](../../conditions/prone.md). The condition is removed afterward.

- Creatures [Immune](../../core-rules/damage.md) to [Thunder](../../core-rules/damage-types/thunder.md) damage can't receive Reverberation.

## How to learn

Granted by the equipment:

- [Gloves of Belligerent Skies](../../equipment/handwear/gloves-of-belligerent-skies.md)

## Notes

- The [Lightning](../../core-rules/damage-types/lightning.md) damage originating from [Lightning Charges](../../conditions/lightning-charges.md) does not seem to trigger the item and thus does not apply [Reverberation](../../conditions/reverberation.md) effect to targets unless on Honour difficulty rules. The [Radiant](../../core-rules/damage-types/radiant.md) from [Morninglord's Radiance](https://bg3.wiki/wiki/Morninglord's_Radiance_(condition)), however, does trigger Reverberation - both on weapon and spell attacks.*(as of [4.1.1.3648072](../../meta/patch-notes.md))*
- The [Thunder](../../core-rules/damage-types/thunder.md) damage from [Phalar Aluve: Shriek](../actions/phalar-aluve-shriek.md) does not activate **Thunderous Conversion** unless on Honour difficulty rules.
- If the wearer's attack adds a 5th stack of Reverberation, the resulting Thunder damage re-applies two more stacks of Reverberation.
- Thunderous Conversion does not work with [Moonbeam](../../spells/level-2/moonbeam.md).

## Bugs

- Though stated "upon the target(s)", **Thunderous Conversion** can only trigger once per attack.
  - This means that AoE spells (e.g., [Radiance of the Dawn](../actions/radiance-of-the-dawn.md) or [Flame Strike](../../spells/level-5/flame-strike.md)) can only apply [Reverberation](../../conditions/reverberation.md) to the first target in the log order, leaving the rest without the effect.
  - This also means that dealing multiple instances of damage in a single attack (e.g., with [Lightning Arrow](../../spells/level-3/lightning-arrow.md)) will still only apply 2 turns of [Reverberation](../../conditions/reverberation.md).
