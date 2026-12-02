---
id: insidious-cold
title_en: Insidious Cold
section: features/passive
source_url: https://bg3.wiki/wiki/Insidious_Cold
source_revision: 444606
source_lastmod: '2026-11-28T13:24:00Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Cold_ChilledOnSpellDamage_Passive
---

# Insidious Cold

**Insidious Cold** is a passive feature that chills your targets whenever you deal cold damage.

## Description

Dealing Cold damage with a spell possibly inflicts [Chilled](../../conditions/chilled.md) upon the target.

## Technical details

UID

`MAG_Cold_ChilledOnSpellDamage_Passive`

Stats functor context: `OnDamage`

## Condition: Chilled

**[Chilled](../../conditions/chilled.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)

- Affected entity is [vulnerable](../../core-rules/resistances.md) to [Cold](../../core-rules/damage-types/cold.md) damage and [resistant](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage.
- Applying [Wet](../../conditions/wet.md) to a chilled entity will make it [Frozen](../../conditions/frozen.md) for Duration: 1 turn.

## How to learn

Granted by the weapons:

- [Mourning Frost](../../equipment/weapons/mourning-frost.md)

## Notes

- A maximum of one target per attack can be Chilled by Insidious Cold.
- Any attack which is both a melee weapon attack and a spell, such as [Booming Blade](../../spells/level-0/booming-blade.md), triggers this passive.
