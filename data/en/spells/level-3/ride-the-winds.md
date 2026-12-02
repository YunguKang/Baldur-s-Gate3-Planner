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

> Not to be confused with [Ride the Wind](https://bg3.wiki/wiki/Ride_the_Wind)

**Ride the Winds** is a [level 3 transmutation spell](https://bg3.wiki/wiki/Spells). It can be cast when wearing the [Amulet of Windrider](https://bg3.wiki/wiki/Amulet_of_Windrider) and transforms the wearer into a small cloud of mist. It is equivalent to [Gaseous Form](https://bg3.wiki/wiki/Gaseous_Form) except it only affects the caster.

## Description

Transform into a cloud, becoming [Resistant](https://bg3.wiki/wiki/Resistant) to all damage, gains [Advantage](https://bg3.wiki/wiki/Advantage) on [Constitution](https://bg3.wiki/wiki/Constitution), [Dexterity](https://bg3.wiki/wiki/Dexterity), and [Strength](https://bg3.wiki/wiki/Strength) [Saving Throws](https://bg3.wiki/wiki/Saving_Throws), and becomes Tiny in size.

While transformed, the target won't be able to attack, cast spells, or talk.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - Range: Self
  - Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest)
  - [Concentration](https://bg3.wiki/wiki/Concentration)
  - Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_MAG_Windrider_GaseousForm`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Gaseous Form

**[Gaseous Form](https://bg3.wiki/wiki/Gaseous_Form_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- Transformed into a cloud of mist.
- [Resistant](https://bg3.wiki/wiki/Damage_Types#Resistance) to all non-magical damage.
- Has [Advantage](https://bg3.wiki/wiki/Advantage) on [Constitution](https://bg3.wiki/wiki/Constitution), [Dexterity](https://bg3.wiki/wiki/Dexterity), and [Strength](https://bg3.wiki/wiki/Strength) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Becomes [Tiny](https://bg3.wiki/wiki/Creature_Size) in size.
- Cannot attack, cast spells, or speak.
- The target's Strength and Dexterity scores are set to 10 while in this form.
- Immune to [Bleeding](https://bg3.wiki/wiki/Bleeding).

### Creature: Gaseous Form (creature)

| [STR](https://bg3.wiki/wiki/Strength) **10** | [DEX](https://bg3.wiki/wiki/Dexterity) **10** | [CON](https://bg3.wiki/wiki/Constitution) **10** |
|---|---|---|
| Armour Class | Armour Class | 10 |
| Size | Size | Tiny |

- **[Dismiss Gaseous Form](https://bg3.wiki/wiki/Dismiss_Gaseous_Form)**: Dismiss your gaseous shape and turn back into your original form.

- **[Fly](https://bg3.wiki/wiki/Fly_(class_action)) (Movement Speed (Half cost))**: Fly to a target position

- **[Ethereal](https://bg3.wiki/wiki/Ethereal)**: Affected entity is incorporeal and can't be [Shoved](https://bg3.wiki/wiki/Shove), [Thrown](https://bg3.wiki/wiki/Throw), or used as an [Improvised Melee Weapon](https://bg3.wiki/wiki/Improvised_Melee_Weapon)

## How to learn

Granted by items:

- [Amulet of Windrider](https://bg3.wiki/wiki/Amulet_of_Windrider)

## Notes

- The description "fits through small openings" includes travelling to different regions by going through small openings (pipes, animal burrows, cat holes, etc.), but also includes moving through 'walls' with openings in them like prison bars and gates.
- As a cloud of mist, the ability to fly is also gained.

## Bugs

- This spell uses [Enlarge (duergar)](https://bg3.wiki/wiki/Enlarge_(duergar)) as a parent, and incorrectly inherits the extra description from that spell which states, "You gain [Advantage](https://bg3.wiki/wiki/Advantage) on [Ability Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) using Strength, and weapon attacks deal an additional 1d4 damage.", though none of this actually applies to Gaseous Form.
