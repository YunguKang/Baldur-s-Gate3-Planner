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

When the wearer deals [Thunder](https://bg3.wiki/wiki/Thunder), [Lightning](https://bg3.wiki/wiki/Lightning), or [Radiant](https://bg3.wiki/wiki/Radiant) damage, inflict 2 turns of [Reverberation](https://bg3.wiki/wiki/Reverberation) upon the target(s).

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Thunder_Reverberation_Gloves_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Reverberation

**[Reverberation](https://bg3.wiki/wiki/Reverberation)**

Duration: 2 turns

- Affected entity has a -1 penalty to [Strength](https://bg3.wiki/wiki/Strength), [Dexterity](https://bg3.wiki/wiki/Dexterity), and [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) per remaining turn.

- When the entity has 5 or more turns of Reverberation, it takes 1d4 [Thunder](https://bg3.wiki/wiki/Thunder)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage and must succeed a [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 10 [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or fall [Prone](https://bg3.wiki/wiki/Prone). The condition is removed afterward.

- Creatures [Immune](https://bg3.wiki/wiki/Damage_Types#Immunity) to [Thunder](https://bg3.wiki/wiki/Thunder) damage can't receive Reverberation.

## How to learn

Granted by the equipment:

- [Gloves of Belligerent Skies](https://bg3.wiki/wiki/Gloves_of_Belligerent_Skies)

## Notes

- The [Lightning](https://bg3.wiki/wiki/Lightning) damage originating from [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges_(condition)) does not seem to trigger the item and thus does not apply [Reverberation](https://bg3.wiki/wiki/Reverberation_(condition)) effect to targets unless on Honour difficulty rules. The [Radiant](https://bg3.wiki/wiki/Radiant) from [Morninglord's Radiance](https://bg3.wiki/wiki/Morninglord%27s_Radiance_(condition)), however, does trigger Reverberation - both on weapon and spell attacks.*(as of [4.1.1.3648072](https://bg3.wiki/wiki/Patch_notes))*
- The [Thunder](https://bg3.wiki/wiki/Thunder) damage from [Phalar Aluve: Shriek](https://bg3.wiki/wiki/Phalar_Aluve:_Shriek) does not activate **Thunderous Conversion** unless on Honour difficulty rules.
- If the wearer's attack adds a 5th stack of Reverberation, the resulting Thunder damage re-applies two more stacks of Reverberation.
- Thunderous Conversion does not work with [Moonbeam](https://bg3.wiki/wiki/Moonbeam).

## Bugs

- Though stated "upon the target(s)", **Thunderous Conversion** can only trigger once per attack.
  - This means that AoE spells (e.g., [Radiance of the Dawn](https://bg3.wiki/wiki/Radiance_of_the_Dawn) or [Flame Strike](https://bg3.wiki/wiki/Flame_Strike)) can only apply [Reverberation](https://bg3.wiki/wiki/Reverberation) to the first target in the log order, leaving the rest without the effect.
  - This also means that dealing multiple instances of damage in a single attack (e.g., with [Lightning Arrow](https://bg3.wiki/wiki/Lightning_Arrow)) will still only apply 2 turns of [Reverberation](https://bg3.wiki/wiki/Reverberation).
