---
id: ride-the-winds
title_en: Ride the Winds
section: spells/level-3
source_url: https://bg3.wiki/wiki/Ride_the_Winds
source_revision: 445161
source_lastmod: '2026-11-28T13:24:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Actions
- Bugs
- Unique Spells
uids:
- Shout_MAG_Windrider_GaseousForm
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Recharge: Long rest'
  - Concentration
  - 'Duration: Until long rest'
---

# Ride the Winds

> Not to be confused with [Ride the Wind](../../features/actions/ride-the-wind.md)

**Ride the Winds** is a [level 3 transmutation spell](../spells.md). It can be cast when wearing the [Amulet of Windrider](../../equipment/amulets/amulet-of-windrider.md) and transforms the wearer into a small cloud of mist. It is equivalent to [Gaseous Form](gaseous-form.md) except it only affects the caster.

## Description

Transform into a cloud, becoming [Resistant](../../core-rules/resistances.md) to all damage, gains [Advantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md), [Dexterity](../../core-rules/abilities/dexterity.md), and [Strength](../../core-rules/abilities/strength.md) [Saving Throws](../../core-rules/saving-throws.md), and becomes Tiny in size.

While transformed, the target won't be able to attack, cast spells, or talk.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: [Long rest](../../core-rules/resting.md)
  - [Concentration](../../core-rules/concentration.md)
  - Duration: Until [long rest](../../core-rules/resting.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_MAG_Windrider_GaseousForm`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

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

- **[Fly](../../features/actions/fly-class-action.md) (Movement Speed (Half cost))**: Fly to a target position

- **[Ethereal](https://bg3.wiki/wiki/Ethereal)**: Affected entity is incorporeal and can't be [Shoved](../../features/actions/shove.md), [Thrown](../../features/actions/throw.md), or used as an [Improvised Melee Weapon](../../features/actions/improvised-melee-weapon.md)

## How to learn

Granted by items:

- [Amulet of Windrider](../../equipment/amulets/amulet-of-windrider.md)

## Notes

- The description "fits through small openings" includes travelling to different regions by going through small openings (pipes, animal burrows, cat holes, etc.), but also includes moving through 'walls' with openings in them like prison bars and gates.
- As a cloud of mist, the ability to fly is also gained.

## Bugs

- This spell uses [Enlarge (duergar)](../level-0/enlarge-duergar.md) as a parent, and incorrectly inherits the extra description from that spell which states, "You gain [Advantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md) using Strength, and weapon attacks deal an additional 1d4 damage.", though none of this actually applies to Gaseous Form.
