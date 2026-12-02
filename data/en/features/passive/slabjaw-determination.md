---
id: slabjaw-determination
title_en: Slabjaw Determination
section: features/passive
source_url: https://bg3.wiki/wiki/Slabjaw_Determination
source_revision: 433146
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Barbarian_Armor_MeatShield_Passive
---

# Slabjaw Determination

**Slabjaw Determination** is a passive feature that increases your health while you rage.

## Description

You gain 15 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points) whenever you [Rage](https://bg3.wiki/wiki/Rage).

## Technical details

UID

`MAG_Barbarian_Armor_MeatShield_Passive`

Stats functor context: `OnStatusApply`

## Condition: Temporary Hit Points (15)

**[Temporary Hit Points](https://bg3.wiki/wiki/Temporary_Hit_Points_(15))**

- Kept from death's door by a brief magical boost. Gained 15 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points).

## How to learn

Granted by the equipment:

- [Bonespike Garb](https://bg3.wiki/wiki/Bonespike_Garb)

## Bugs

- The temporary hit points only have a `StackPriority` of 1, and as such are overridden by any other source of temporary hit points that have a `StackPriority` of 1 or higher, even if the new source is of a lesser value.
