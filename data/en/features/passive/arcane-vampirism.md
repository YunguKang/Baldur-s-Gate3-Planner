---
id: arcane-vampirism
title_en: Arcane Vampirism
section: features/passive
source_url: https://bg3.wiki/wiki/Arcane_Vampirism
source_revision: 432068
source_lastmod: '2026-11-28T13:26:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_LC_CazadorVampiric_Quarterstaff_Passive
---

# Arcane Vampirism

**Arcane Vampirism** is a passive feature that heals the wearer whenever the wearer applies a negative effect from spells.

## Description

When the creatures affected by your spells fail any associated [Saving Throws](../../core-rules/saving-throws.md), you regain 1d4 [Hit Points](../../core-rules/hit-points.md).

## Technical details

UID

`MAG_LC_CazadorVampiric_Quarterstaff_Passive`

Stats functor context: `OnAttack`, `OnStatusApply`

## How to learn

Granted by the weapons:

- [Woe](../../equipment/weapons/woe.md)

Used by creatures:

- [Cazador Szarr](../../creatures/cazador-szarr.md)

## Notes

- The healing effect can only heal the caster once per spell, even if multiple creatures fail their saving throws.

## Bugs

- Despite the description, the healing effect is not limited to being triggered solely on [spells](../../spells/spells.md). It will trigger on *any* attack that includes a saving throw component, such as [Lacerate](../actions/lacerate.md), even if that attack misses and no saving throw was rolled.

## Brief preview

[Healed](../../core-rules/healing.md) for 1d4 when a target fails a [save](../../core-rules/saving-throws.md).
