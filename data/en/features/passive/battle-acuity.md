---
id: battle-acuity
title_en: Battle Acuity
section: features/passive
source_url: https://bg3.wiki/wiki/Battle_Acuity
source_revision: 432108
source_lastmod: '2026-11-28T13:24:35Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_ElementalGish_ArcaneAcuity_Helmet_Passive
---

# Battle Acuity

**Battle Acuity** is a passive feature that empowers your spellcasting when you deal weapon damage.

## Description

Whenever you deal damage with a weapon attack, you gain [Arcane Acuity](https://bg3.wiki/wiki/Arcane_Acuity) for 2 turns.

## Technical details

UID

`MAG_ElementalGish_ArcaneAcuity_Helmet_Passive`

Stats functor context: `OnDamage`

## Condition: Arcane Acuity

**[Arcane Acuity](https://bg3.wiki/wiki/Arcane_Acuity)**

Duration: 2 turns

- Affected entity has a +1 bonus to its spell [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and spell [Difficulty Class](https://bg3.wiki/wiki/Spell_save_DC) for each remaining turn.
- Reduce the duration by 2 each time the entity takes damage.

## How to learn

Granted by the equipment:

- [Helmet of Arcane Acuity](https://bg3.wiki/wiki/Helmet_of_Arcane_Acuity)

## Notes

- Although not explicitly stated in the description, Battle Acuity triggers upon dealing weapon damage to objects as well as creatures.

## Bugs

- Battle Acuity triggers multiple times per attack with spells that are considered weapon attacks and include multiple `DealDamage` functions, such as [Booming Blade](https://bg3.wiki/wiki/Booming_Blade) and the various [Smite](https://bg3.wiki/wiki/Smite) spells.
