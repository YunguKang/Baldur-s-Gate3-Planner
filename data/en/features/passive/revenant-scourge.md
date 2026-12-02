---
id: revenant-scourge
title_en: Revenant Scourge
section: features/passive
source_url: https://bg3.wiki/wiki/Revenant_Scourge
source_revision: 413217
source_lastmod: '2026-11-28T13:23:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_UndeadSlayer_Passive
---

# Revenant Scourge

**Revenant Scourge** is a passive feature that grants a bonus to attacks and damage on undead creatures.

## Description

When used against undead creatures this weapon has +1d4 bonus to Attack and Damage rolls.

## Technical details

UID

`MAG_UndeadSlayer_Passive`

## How to learn

Granted by the weapons:

- [The Long Arm of the Gur](../../equipment/weapons/the-long-arm-of-the-gur.md)
- [Undead Slayer Crossbow](../../equipment/weapons/undead-slayer-crossbow.md) *(inaccessible)*

## Notes

- [The Long Arm of the Gur](../../equipment/weapons/the-long-arm-of-the-gur.md) is a local item that inherits from the [Undead Slayer Crossbow](../../equipment/weapons/undead-slayer-crossbow.md). It doesn't inherit the hidden status condition `MAG_UNDEAD_SLAYER_BLESS` which is required for Revenant Scourge to function. However since the stats entry common to both points to the parent, the former can be converted into the latter by:
  - Recruiting a hireling, having them equip *The Long Arm of the Gur*, dismissing them to the Fugue Plane, then recruiting them again.
  - Using the [Invoke Duplicity](../actions/invoke-duplicity.md) exploit to duplicate *The Long Arm of the Gur* into the *Undead Slayer Crossbow*.
