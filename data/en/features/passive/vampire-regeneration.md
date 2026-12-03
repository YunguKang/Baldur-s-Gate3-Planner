---
id: vampire-regeneration
title_en: Vampire Regeneration
section: features/passive
source_url: https://bg3.wiki/wiki/Vampire_Regeneration
source_revision: 433408
source_lastmod: '2026-11-28T13:22:51Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
- Toggleable passive features
uids:
- Regeneration_Vampire
properties:
  _: Toggleable
---

# Vampire Regeneration

**Vampire Regeneration** is a passive feature that allows a [Vampire](../../races/vampire.md) to regenerate 10 hit points at the start of its turn.

## Description

The vampire regains 10 [Hit Points](../../core-rules/hit-points.md) at the start of its turn if it isn't in sunlight, or has taken [Radiant](../../core-rules/damage-types/radiant.md) damage or damage from [Holy Water](../../items/consumables/holy-water.md), in which case this trait doesn't function until the start of its next turn.

## Properties

- **Details**

- Toggleable

## Technical details

UID

`Regeneration_Vampire`

Property flags: Highlighted, IsToggled, ToggledDefaultOn

Enabled context: `OnObscurityChanged`

## Condition: Vampire Regeneration

**[Vampire Regeneration](../../conditions/vampire-regeneration-condition.md)**

- The vampire regains 20 [hit points](../../core-rules/hit-points.md) at the start of its turn, unless it is in sunlight, or has taken radiant damage or damage from holy water.

## How to learn

Used by creatures:

- [Andrik](../../creatures/andrik.md), [Antwun Dufay](../../creatures/antwun-dufay.md), [Aurelia](../../creatures/aurelia.md), [Cazador Szarr](../../creatures/cazador-szarr.md), [Chessa](../../creatures/chessa.md), [Dalyria](../../creatures/dalyria.md), [Gondlemead](../../creatures/gondlemead.md), [Hapdim](../../creatures/hapdim.md), [Kass](../../creatures/kass.md), [Leon](../../creatures/leon.md), [Misha](../../creatures/misha.md), [Petras](../../creatures/petras.md), [Sebastian](../../creatures/sebastian.md), [Vanja](../../creatures/vanja.md), [Violet](../../creatures/violet.md), [Wensleydale](../../creatures/wensleydale.md), [Yousen](../../creatures/yousen.md)

## Brief preview

Heals 10 [HP](https://bg3.wiki/wiki/HP) per turn, unless under sunlight or recently taken [radiant](../../core-rules/damage-types/radiant.md) damage.
