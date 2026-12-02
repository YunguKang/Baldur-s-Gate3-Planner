---
id: troubadours-wonder
title_en: Troubadour's Wonder
section: features/passive
source_url: https://bg3.wiki/wiki/Troubadour's_Wonder
source_revision: 439609
source_lastmod: '2026-11-28T13:25:12Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_WondrousGloves_Passive
---

# Troubadour's Wonder

**Troubadour's Wonder** is a passive feature that boosts a bard's ability to inspire.

## Description

Your [Armour Class](https://bg3.wiki/wiki/Armour_Class) increases by **1**. In addition, if you have [Bardic Inspiration](https://bg3.wiki/wiki/Bardic_Inspiration_(class_action)), you gain 1 more use of it.

## Technical details

UID

`MAG_WondrousGloves_Passive`

Stats functor context: `OnAttack`, `OnCast`

## How to learn

Granted by the equipment:

- [Wondrous Gloves](https://bg3.wiki/wiki/Wondrous_Gloves)

## Notes

- Troubadour's Wonder does not give the [Bardic Inspiration](https://bg3.wiki/wiki/Bardic_Inspiration_(class_action)) feature to a character who does not already have it, even though it causes a Bardic Inspiration icon to appear on the resource bar. The AC bonus is provided to all characters.

## Bugs

- Troubadour's Wonder can grant an extra Bardic Inspiration Charge once *per character* per long rest, despite the Wondrous Gloves: Bardic Inspiration Depleted condition on the item.
