---
id: magical-ambush
title_en: Magical Ambush
section: features/passive
source_url: https://bg3.wiki/wiki/Magical_Ambush
source_revision: 432817
source_lastmod: '2026-11-28T13:22:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class features
- Passive features
uids:
- MagicalAmbush
---

# Magical Ambush

**Magical Ambush** is a togglable passive gained by [Arcane Tricksters](https://bg3.wiki/wiki/Arcane_Trickster) at Level 9. Magical Ambush allows the Rogue to circumvent their target's defenses when casting spells while hidden.

## Description

While you are [Hiding](https://bg3.wiki/wiki/Hiding), your targets have [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) against your [Spells](https://bg3.wiki/wiki/Spells).

## Technical details

UID

`MagicalAmbush`

Property flags: Highlighted

Stats functor context: `OnStatusApplied`

## Condition: Magical Ambush

**[Magical Ambush](https://bg3.wiki/wiki/Magical_Ambush_(condition))**

- Affected entity is [hidden](https://bg3.wiki/wiki/Hiding). Creatures have [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) against its spells.

## How to learn

Classes:

- Class level 9: [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster)

## Notes

- Most direct damage saving throw spells like [Burning Hands](https://bg3.wiki/wiki/Burning_Hands) *do* apply the effect.
- Most direct control saving throw spells like [Hold Person](https://bg3.wiki/wiki/Hold_Person) *do* apply the effect, but on the initial saving throw only.
- Most ground spells like [Wall of Fire](https://bg3.wiki/wiki/Wall_of_Fire) and [Glyph of Warding](https://bg3.wiki/wiki/Glyph_of_Warding) do *not* apply the effect.
- [Reduce](https://bg3.wiki/wiki/Reduce) and [Telekinesis](https://bg3.wiki/wiki/Telekinesis) are exceptions that do *not* apply the effect due to how they are coded.
