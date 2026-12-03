---
id: superior-darkvision
title_en: Superior Darkvision
section: features/passive
source_url: https://bg3.wiki/wiki/Superior_Darkvision
source_revision: 433312
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Racial features
- Passive features
uids:
- SuperiorDarkvision
---

# Superior Darkvision

> For the same passive grants to Shadow Magic sorcerers, see [Eyes of the Dark](eyes-of-the-dark.md).

**Superior Darkvision** is a passive feature that prevents [Disadvantage](../../core-rules/advantage.md) when attacking creatures in the dark within 24 m (80 ft), double the distance of normal [Darkvision](darkvision.md).

## Description

Can see in the dark up to 24 m (80 ft).

## Technical details

UID

`SuperiorDarkvision`

Property flags: Highlighted

## How to learn

Classes:

- Class level 3: [Gloom Stalker](../../classes/subclasses/gloom-stalker.md)

Races:

- Character level 1: [Drow](../../races/drow.md), [Duergar](../../races/dwarf.md), and [Deep Gnome](../../races/gnome.md)

([Character level](../../core-rules/character-level.md) is the sum of all class levels for a multi-classed character.)

Used by creatures:

- [Aminah](../../creatures/aminah.md), [Anouk](../../creatures/anouk.md), [Argram](../../creatures/argram.md), [Barcus Wroot](../../creatures/barcus-wroot.md), [Beldron](../../creatures/beldron.md), [Belub](../../creatures/belub.md), [Bonna](../../creatures/bonna.md), [Brathwen](../../creatures/brathwen.md), [Brithvar](../../creatures/brithvar.md), [Brounce](../../creatures/brounce.md), [Bumpnagel](../../creatures/bumpnagel.md), [Dalthar](../../creatures/dalthar.md), [Danna](../../creatures/danna.md), [Drar](../../creatures/drar.md), [Duergar Spore Servant (guard caster)](../../creatures/duergar-spore-servant-guard-caster.md), [Dulbers Frint](../../creatures/dulbers-frint.md), [Dunnol](../../creatures/dunnol.md), [Elenna Thrinn](../../creatures/elenna-thrinn.md), [Fonmara](../../creatures/fonmara.md), [Fuffi Fuffers](../../creatures/fuffi-fuffers.md), [Fulguro](../../creatures/fulguro.md), [Garmor](../../creatures/garmor.md), [Gekh Coal](../../creatures/gekh-coal.md), [Gergerann](../../creatures/gergerann.md), [Gipkins Jared](../../creatures/gipkins-jared.md), [Greymon](../../creatures/greymon.md), [Grumm](../../creatures/grumm.md), [Grundril](../../creatures/grundril.md), [Havkelaag](../../creatures/havkelaag.md), [Hogi Nuners](../../creatures/hogi-nuners.md), [Holvik](../../creatures/holvik.md), [Hurk](../../creatures/hurk.md), [Jerris](../../creatures/jerris.md), [Kettel](../../creatures/kettel.md), [Kirgrath](../../creatures/kirgrath.md), [Kith](../../creatures/kith.md), [Kree Derryck](../../creatures/kree-derryck.md), [Kur](../../creatures/kur.md), [Laridda](../../creatures/laridda.md), [Lava Elemental (creature)](../../creatures/lava-elemental-creature.md), [Lorlarrio](../../creatures/lorlarrio.md), [Lunkbug](../../creatures/lunkbug.md), [Lurgan](../../creatures/lurgan.md), [Magmar](../../creatures/magmar.md), [Meerna](../../creatures/meerna.md), [Minthara](../../creatures/minthara.md), [Mirthis](../../creatures/mirthis.md), [Moorcombe](../../creatures/moorcombe.md), [Morghal](../../creatures/morghal.md), [Morgya](../../creatures/morgya.md), [Murmath](../../creatures/murmath.md), [Orgarth](../../creatures/orgarth.md), [Philomeen](../../creatures/philomeen.md), [Pistle](../../creatures/pistle.md), [Shadow-Cursed Needle Blight](../../creatures/shadow-cursed-needle-blight.md), [Shadow-Cursed Shambling Mound](../../creatures/shadow-cursed-shambling-mound.md), [Shadow-Cursed Vine Blight](../../creatures/shadow-cursed-vine-blight.md), [Shattered Duergar](../../creatures/shattered-duergar.md), [Skarjall](../../creatures/skarjall.md), [Skickpit](../../creatures/skickpit.md), [Thudd](../../creatures/thudd.md), [Thulla](../../creatures/thulla.md), [Ver'yll Wenkiir](../../creatures/veryll-wenkiir.md), [Viss](../../creatures/viss.md), [Welso](../../creatures/welso.md), [Wicky](../../creatures/wicky.md), [Wrint Sprigley](../../creatures/wrint-sprigley.md)

## Notes

- When a [hiding](../actions/hide.md) creature enters the line of sight of a non-allied creature with superior darkvision, and is within the range of superior darkvision:
  - Being [Lightly Obscured](../../conditions/lightly-obscured.md) counts as being under [Clear Area](../../conditions/clear-area.md) instead.
  - Being [Heavily Obscured](../../conditions/heavily-obscured.md) counts as being [Lightly Obscured](../../conditions/lightly-obscured.md) instead.

## Bugs

- The passive vision cone from Superior Darkvision is non-functional for Duergar. They possess both the 'Darkvision' and 'Superior Darkvision' passives, and because of how the conflict between these two is resolved by the game-engine for this race, the smaller vision cone from standard Darkvision always overwrites the larger one from Superior Darkvision. However, Superior Darkvision still prevents Disadvantage from a larger distance (24 m (80 ft)) compared to standard Darkvision (12 m (40 ft)).
