---
id: tipplers-rage
title_en: Tippler's Rage
section: features/passive
source_url: https://bg3.wiki/wiki/Tippler's_Rage
source_revision: 433356
source_lastmod: '2026-11-28T13:23:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_TWN_Brewer_DrunkardRage_Passive
---

# Tippler's Rage

**Tippler's Rage** is a passive feature that enhances your chance to hit and causes a blast with extra damage, but only while drunk.

## Description

While you are [Drunk](https://bg3.wiki/wiki/Drunk), you have [Advantage](https://bg3.wiki/wiki/Advantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll). You also create a blast with each melee hit landed, dealing 1d4 [Thunder](https://bg3.wiki/wiki/Thunder) damage to all creatures and objects in a radius of 3 m (10 ft), excluding yourself.

## Technical details

UID

`MAG_TWN_Brewer_DrunkardRage_Passive`

Stats functor context: `OnStatusApplied`, `OnStatusRemoved`

## Condition: Tippler's Rage

**[Tippler's Rage](https://bg3.wiki/wiki/Tippler%27s_Rage_(condition))**

- While the affected entity is [Drunk](https://bg3.wiki/wiki/Alcohol_(condition)), it has [Advantage](https://bg3.wiki/wiki/Advantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll). It also creates a blast with each melee hit landed, dealing 1d4 [Thunder](https://bg3.wiki/wiki/Thunder) damage to all creatures and objects in a radius of 3 m (10 ft), excluding the wielder.

## How to learn

Granted by the weapons:

- [Punch-Drunk Bastard](https://bg3.wiki/wiki/Punch-Drunk_Bastard)

## Notes

- When the in-game description of Tippler's Rage mentions being drunk, it is referring to the [Drunk](https://bg3.wiki/wiki/Drunk), [Drunk (Drunken Master)](https://bg3.wiki/wiki/Drunk_(Drunken_Master)), and [Alcohol](https://bg3.wiki/wiki/Alcohol_(condition)) conditions.
- Although not specified with the in-game description, the [Thunder](https://bg3.wiki/wiki/Thunder) damage from Tippler's Rage only triggers on melee weapon attacks.

## Bugs

- While 'drunk', [Advantage](https://bg3.wiki/wiki/Advantage) from Tippler's Rage applies to *any* attack roll made by the wielder – including [throw](https://bg3.wiki/wiki/Throw), and spell attack rolls.
- Attacks which deal multiple instances of damage (e.g., the various [Smite](https://bg3.wiki/wiki/Smite) spells or [Booming Blade](https://bg3.wiki/wiki/Booming_Blade)) will also trigger multiple instances of Tippler's Rage.
