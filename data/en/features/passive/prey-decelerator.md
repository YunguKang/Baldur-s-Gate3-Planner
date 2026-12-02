---
id: prey-decelerator
title_en: Prey Decelerator
section: features/passive
source_url: https://bg3.wiki/wiki/Prey_Decelerator
source_revision: 432963
source_lastmod: '2026-11-28T13:24:00Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_BG_SlowedOnCrit_Passive
---

# Prey Decelerator

**Prey Decelerator** is a passive feature that slows down targets you critically hit.

## Description

When this weapon lands a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit), it also [Slows](https://bg3.wiki/wiki/Slowed) the target creature.

## Technical details

UID

`MAG_BG_SlowedOnCrit_Passive`

Stats functor context: `OnDamage`

## Condition: Slowed

**[Slowed](https://bg3.wiki/wiki/Slowed)**

Duration: 2 turns

- Affected entity's [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is halved, and its [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) are reduced by 2.
- The entity can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction)*[[See Notes](https://bg3.wiki/wiki/Slowed#Notes)]* or make more than 1 attack per turn,*[[See: Bugs](https://bg3.wiki/wiki/Slowed#Bugs)]* and can only take either an [Action](https://bg3.wiki/wiki/Resources#Action) or a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).
- Spells cast might be delayed for 1 turn.*[[See: Bugs](https://bg3.wiki/wiki/Slowed#Bugs)]*

## How to learn

Granted by the weapons:

- [Blightbringer](https://bg3.wiki/wiki/Blightbringer)

## Notes

- The Slow condition is only applied on attacks made with the weapon that has the Prey Decelerator feature.
