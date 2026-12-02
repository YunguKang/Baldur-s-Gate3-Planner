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

While you are [Drunk](../../conditions/drunk.md), you have [Advantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). You also create a blast with each melee hit landed, dealing 1d4 [Thunder](../../core-rules/damage-types/thunder.md) damage to all creatures and objects in a radius of 3 m (10 ft), excluding yourself.

## Technical details

UID

`MAG_TWN_Brewer_DrunkardRage_Passive`

Stats functor context: `OnStatusApplied`, `OnStatusRemoved`

## Condition: Tippler's Rage

**[Tippler's Rage](https://bg3.wiki/wiki/Tippler's_Rage_(condition))**

- While the affected entity is [Drunk](../../conditions/alcohol-condition.md), it has [Advantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). It also creates a blast with each melee hit landed, dealing 1d4 [Thunder](../../core-rules/damage-types/thunder.md) damage to all creatures and objects in a radius of 3 m (10 ft), excluding the wielder.

## How to learn

Granted by the weapons:

- [Punch-Drunk Bastard](../../equipment/weapons/punch-drunk-bastard.md)

## Notes

- When the in-game description of Tippler's Rage mentions being drunk, it is referring to the [Drunk](../../conditions/drunk.md), [Drunk (Drunken Master)](https://bg3.wiki/wiki/Drunk_(Drunken_Master)), and [Alcohol](../../conditions/alcohol-condition.md) conditions.
- Although not specified with the in-game description, the [Thunder](../../core-rules/damage-types/thunder.md) damage from Tippler's Rage only triggers on melee weapon attacks.

## Bugs

- While 'drunk', [Advantage](../../core-rules/advantage.md) from Tippler's Rage applies to *any* attack roll made by the wielder – including [throw](../actions/throw.md), and spell attack rolls.
- Attacks which deal multiple instances of damage (e.g., the various [Smite](../../spells/other/smite.md) spells or [Booming Blade](../../spells/level-0/booming-blade.md)) will also trigger multiple instances of Tippler's Rage.
