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

Whenever you deal damage with a weapon attack, you gain [Arcane Acuity](../../conditions/arcane-acuity.md) for 2 turns.

## Technical details

UID

`MAG_ElementalGish_ArcaneAcuity_Helmet_Passive`

Stats functor context: `OnDamage`

## Condition: Arcane Acuity

**[Arcane Acuity](../../conditions/arcane-acuity.md)**

Duration: 2 turns

- Affected entity has a +1 bonus to its spell [Attack Rolls](../../core-rules/attacks.md) and spell [Difficulty Class](../../core-rules/dice-rolls.md) for each remaining turn.
- Reduce the duration by 2 each time the entity takes damage.

## How to learn

Granted by the equipment:

- [Helmet of Arcane Acuity](../../equipment/headwear/helmet-of-arcane-acuity.md)

## Notes

- Although not explicitly stated in the description, Battle Acuity triggers upon dealing weapon damage to objects as well as creatures.

## Bugs

- Battle Acuity triggers multiple times per attack with spells that are considered weapon attacks and include multiple `DealDamage` functions, such as [Booming Blade](../../spells/level-0/booming-blade.md) and the various [Smite](../../spells/other/smite.md) spells.
