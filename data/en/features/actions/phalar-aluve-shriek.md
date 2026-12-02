---
id: phalar-aluve-shriek
title_en: 'Phalar Aluve: Shriek'
section: features/actions
source_url: https://bg3.wiki/wiki/Phalar_Aluve:_Shriek
source_revision: 447845
source_lastmod: '2026-11-28T13:27:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Class actions
- Actions
- Sources of Thunder damage
- Bugs
uids:
- Shout_MAG_Harpers_SingingSword_Shriek
properties:
  Cost: Action
  'Damage: 1~4': 1d4 Thunder (Per damage instance)
  Details:
  - 'Range: Self'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Targets: All enemies in range'
  - 'Recharge: Short rest'
  - 'Duration: 5 turns'
---

# Phalar Aluve: Shriek

**Phalar Aluve: Shriek** is a class action granted by [Phalar Aluve](https://bg3.wiki/wiki/Phalar_Aluve). It is a variant of [Phalar Aluve: Melody](https://bg3.wiki/wiki/Phalar_Aluve:_Melody). The sword penalises nearby enemies' [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) and [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and causes them to take additional [Thunder](https://bg3.wiki/wiki/Thunder) damage whenever they are damaged.

## Description

The sword Shrieks. All enemies within 6 m (20 ft) of range have a **1d4** penalty to all*[See: Bugs]* [Saving Throws](https://bg3.wiki/wiki/Saving_Throw). Affected creatures receive an extra 1d4 [Thunder](https://bg3.wiki/wiki/Thunder)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage.

The sword will stop shrieking if unequipped.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~4**: 1d4 [Thunder](https://bg3.wiki/wiki/Thunder) (Per damage instance)
- **Details**
  - Range: Self
  - AoE: 6 m (20 ft) Radius
  - Targets: All enemies in range
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Duration: 5 turns

## Technical details

UID

`Shout_MAG_Harpers_SingingSword_Shriek`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Singing Sword: Shrieking

**[Singing Sword: Shrieking](https://bg3.wiki/wiki/Singing_Sword:_Shrieking)**

Duration: 5 turns

- Enemies within 6 m (20 ft) of range have **1d4** penalty to all*[[See: Bugs](https://bg3.wiki/wiki/Singing_Sword:_Shrieking#Bugs)]* [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) and [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and take an additional 1d4 [Thunder](https://bg3.wiki/wiki/Thunder) damage.

## How to learn

Granted by items:

- [Phalar Aluve](https://bg3.wiki/wiki/Phalar_Aluve)

This spell is a variation of:<br>[Phalar Aluve: Melody](https://bg3.wiki/wiki/Phalar_Aluve:_Melody)

## Notes

- The condition *Singing Sword: Shrieking* is applied to the wielder of Phalar Aluve.
- The condition *Singing Sword: Shriek* is applied to enemies within the area of effect.
- Despite what the in-game descriptions implies, the additional thunder damage triggers on *any* damage dealt to targets in aura from any source (not just from weapon attacks from Phalar Aluve, and not just damage from direct party members). Effects that hit multiple times (such as [Magic Missile](https://bg3.wiki/wiki/Magic_Missile)) trigger the thunder damage multiple times.
- The 1d4 [Thunder](https://bg3.wiki/wiki/Thunder) damage does not trigger items or effects which require thunder damage, such as [Hat of Storm Scion's Power](https://bg3.wiki/wiki/Hat_of_Storm_Scion%27s_Power), [Gloves of Belligerent Skies](https://bg3.wiki/wiki/Gloves_of_Belligerent_Skies), or [Prophecy: Thunderous Applause](https://bg3.wiki/wiki/Prophecy:_Thunderous_Applause) regardless of whether the character triggering the damage has the item/effect or is the character activating Phalar Aluve: Shriek. This is because the thunder damage dealt to the enemy is from a passive effect placed *on* the enemy, rather than originating from the attacker which is necessary to trigger any such items or effect.
  - This effect is changed in *Honour* difficulty, and functions as expected.

## Bugs

- Despite its description, Shriek affects all saving throws *and* attack rolls made by the affected target.
