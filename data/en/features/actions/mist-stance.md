---
id: mist-stance
title_en: Mist Stance
section: features/actions
source_url: https://bg3.wiki/wiki/Mist_Stance
source_revision: 382494
source_lastmod: '2026-11-28T13:25:05Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Ki actions
uids:
- Shout_GaseousForm_Monk
properties:
  Cost: Action + 4 Ki Points
  Details:
  - 'Range: Self'
  - Concentration
---

# Mist Stance

**Mist Stance** is a class action that allows the [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) monk to cast the equivalent of the level 3 [Wizard](../../classes/wizard.md) spell [Gaseous Form](../../spells/level-3/gaseous-form.md) that can only affect the caster.

## Description

Transform into a tiny gas cloud. It can't fall, and fits through small openings. It is very hard to damage.

The cloud has [Advantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md), [Dexterity](../../core-rules/abilities/dexterity.md), and [Strength](../../core-rules/abilities/strength.md) [Saving Throws](../../core-rules/saving-throws.md).

While transformed, the target won't be able to attack, cast spells, or talk.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + 4 [Ki Points](../other/ki-point.md)
- **Details**
  - Range: Self
  - [Concentration](../../core-rules/concentration.md)

## Technical details

UID

`Shout_GaseousForm_Monk`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag))

## Grants:

- [Fly (class action)](fly-class-action.md)
- [Martial Arts: Bonus Unarmed Strike](../passive/martial-arts-bonus-unarmed-strike.md)

## Condition: Gaseous Form

**[Gaseous Form](../../conditions/gaseous-form-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Transformed into a cloud of mist.
- [Resistant](../../core-rules/damage.md) to all non-magical damage.
- Has [Advantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md), [Dexterity](../../core-rules/abilities/dexterity.md), and [Strength](../../core-rules/abilities/strength.md) [Saving Throws](../../core-rules/saving-throws.md).
- Becomes [Tiny](https://bg3.wiki/wiki/Creature_Size) in size.
- Cannot attack, cast spells, or speak.
- The target's Strength and Dexterity scores are set to 10 while in this form.
- Immune to [Bleeding](../../conditions/bleeding.md).

### Creature: Gaseous Form (creature)

| [STR](../../core-rules/abilities/strength.md) **10** | [DEX](../../core-rules/abilities/dexterity.md) **10** | [CON](../../core-rules/abilities/constitution.md) **10** |
|---|---|---|
| Armour Class | Armour Class | 10 |
| Size | Size | Tiny |

- **[Dismiss Gaseous Form](https://bg3.wiki/wiki/Dismiss_Gaseous_Form)**: Dismiss your gaseous shape and turn back into your original form.

- **[Fly](fly-class-action.md) (Movement Speed (Half cost))**: Fly to a target position

- **[Ethereal](https://bg3.wiki/wiki/Ethereal)**: Affected entity is incorporeal and can't be [Shoved](shove.md), [Thrown](throw.md), or used as an [Improvised Melee Weapon](improvised-melee-weapon.md)

## How to learn

Classes:

- Class level 11: [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md)

## Notes

- The description "fits through small openings" includes traveling to different regions by going through small openings (pipes, animal burrows, cat holes, etc.), but also includes moving through 'walls' with openings in them like prison bars and gates.
- As a cloud of mist, the ability to fly is also gained.
