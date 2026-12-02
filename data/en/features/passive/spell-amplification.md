---
id: spell-amplification
title_en: Spell Amplification
section: features/passive
source_url: https://bg3.wiki/wiki/Spell_Amplification
source_revision: 433179
source_lastmod: '2026-11-28T13:24:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_LC_TheAmplifier_Amulet_Passive
---

# Spell Amplification

**Spell Amplification** is a passive feature that grants extra spells.

## Description

You gain an additional [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots).

## Technical details

UID

`MAG_LC_TheAmplifier_Amulet_Passive`

Stats functor context: `OnAttack`, `OnCast`

## How to learn

Granted by the equipment:

- [Spell Savant Amulet](https://bg3.wiki/wiki/Spell_Savant_Amulet)

## Bugs

- Spell Amplification can grant an extra spell slot once *per character* per long rest, despite the Spell Slot Depleted condition on the item.
- A level 1 spell upcast to consume a level 2 spell slot does not "deplete" this passive, allowing it to be unequipped and re-equipped for a new free level 2 spell slot repeatedly.
