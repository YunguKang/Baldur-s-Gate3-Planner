---
id: grave-magic
title_en: Grave Magic
section: features/passive
source_url: https://bg3.wiki/wiki/Grave_Magic
source_revision: 432607
source_lastmod: '2026-11-28T13:22:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- GraveMagic
---

# Grave Magic

**Grave Magic** is a passive feature available to [Cult of the Absolute](../../unsorted/absolute.md) [Necromancers](https://bg3.wiki/wiki/Necromancer). It gives them an extra 1d8 Necrotic damage to their spell attacks.

## Description

Whenever you deal damage with a spell, deal an additional 1d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage.

## Technical details

UID

`GraveMagic`

## How to learn

Used by creatures:

- [Balthazar](../../creatures/balthazar.md), [Duckie Verish](../../creatures/duckie-verish.md), [Kressa Bonedaughter](../../creatures/kressa-bonedaughter.md), [Radija](../../creatures/radija.md), [Sarabayle](../../creatures/sarabayle.md), [Susdera](../../creatures/susdera.md), [Willinx Jindlebee](../../creatures/willinx-jindlebee.md)

## Bugs

- Due to an incorrectly used `DamageBonus` function, the bonus damage can never critically hit even if the spell's attack roll does.
