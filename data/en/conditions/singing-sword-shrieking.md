---
id: singing-sword-shrieking
title_en: 'Singing Sword: Shrieking'
section: conditions
source_url: https://bg3.wiki/wiki/Singing_Sword:_Shrieking
source_revision: 447846
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- Has stack type
- Has stack priority
- Has status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- MAG_HARPERS_SINGING_SWORD_SHRIEKING_AURA
- MAG_HARPERS_SINGING_SWORD_SINGING_AURA
---

# Singing Sword: Shrieking

**Singing Sword: Shrieking**

- Enemies within 6 m (20 ft) of range have **1d4** penalty to all*[See: Bugs]* [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) and [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and take an additional 1d4 [Thunder](https://bg3.wiki/wiki/Thunder) damage.

## Technical details

UID

`MAG_HARPERS_SINGING_SWORD_SHRIEKING_AURA`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `MAG_HARPERS_SINGING_SWORD_SINGING_AURA`

[If already applied](https://bg3.wiki/wiki/Conditions#Stack_type): replace current

[Stack priority](https://bg3.wiki/wiki/Stack_priority): 1

[More properties](https://bg3.wiki/wiki/Status_properties): [BringIntoCombat](https://bg3.wiki/wiki/Status_properties/BringIntoCombat), [InitiateCombat](https://bg3.wiki/wiki/Status_properties/InitiateCombat)

## Condition: Singing Sword: Shriek

**[Singing Sword: Shriek](https://bg3.wiki/wiki/Singing_Sword:_Shriek)**

Radius: 6 m (20 ft)

- Affected entity has **1d4** penalty to all*[[See: Bugs](https://bg3.wiki/wiki/Singing_Sword:_Shriek#Bugs)]* [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) and [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll). When it is damaged, it takes an additional 1d4 [Thunder](https://bg3.wiki/wiki/Thunder) damage.

## Bugs

- The in-game tooltip specifies that Shriek applies the penalty to mental [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) but it actually applies to all saving throws *and* attack rolls.
- The 1d4 [Thunder](https://bg3.wiki/wiki/Thunder) damage does not trigger items or effects which require thunder damage, such as [Hat of Storm Scion's Power](https://bg3.wiki/wiki/Hat_of_Storm_Scion%27s_Power), [Gloves of Belligerent Skies](https://bg3.wiki/wiki/Gloves_of_Belligerent_Skies), or [Prophecy: Thunderous Applause](https://bg3.wiki/wiki/Prophecy:_Thunderous_Applause) regardless of whether the character triggering the damage has the item/effect or is the character activating [Phalar Aluve: Shriek](https://bg3.wiki/wiki/Phalar_Aluve:_Shriek). This is because the thunder damage dealt to the enemy is from a passive effect placed *on* the enemy, rather than originating from the attacker which is necessary to trigger any such items or effect.
  - This effect is changed in *Honour* difficulty, and functions as expected.

## Sources of Singing Sword: Shrieking

- [Phalar Aluve: Shriek](https://bg3.wiki/wiki/Phalar_Aluve:_Shriek)

## Conditions with the same stack ID

Conditions with the

stack ID

MAG_HARPERS_SINGING_SWORD_SINGING_AURA

, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Singing Sword: Shrieking | • Enemies within 6 m (20 ft) of range have **1d4** penalty to all*[See: Bugs]* [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) and [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and take an additional 1d4 [Thunder](https://bg3.wiki/wiki/Thunder) damage. |
| [Singing Sword: Singing](https://bg3.wiki/wiki/Singing_Sword:_Singing) | • All allies within 6 m (20 ft) of range have 1d4 bonus to [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw). |
