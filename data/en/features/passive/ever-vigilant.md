---
id: ever-vigilant
title_en: Ever Vigilant
section: features/passive
source_url: https://bg3.wiki/wiki/Ever_Vigilant
source_revision: 432521
source_lastmod: '2026-11-28T13:26:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
- Sources of Temporary HP
uids:
- MAG_Rage_TempHPOnExit_Passive
---

# Ever Vigilant

**Ever Vigilant** is a passive feature that grants extra hit points when the user end's their rage intentionally.

## Description

When the wearer chooses to [End their Rage](../actions/end-rage.md), they gain 15 [temporary hit points](../../core-rules/hit-points.md).

Can only have temporary hit points from one source.

## Technical details

UID

`MAG_Rage_TempHPOnExit_Passive`

Stats functor context: `OnCast`

## Condition: Temporary Hit Points (Ever Vigilant)

**[Temporary Hit Points](../../conditions/temporary-hit-points-ever-vigilant.md)**

- Kept from death's door by a brief magical boost. Gained 15 [temporary hit points](../../core-rules/hit-points.md).

## How to learn

Granted by the equipment:

- [Reason's Grasp](../../equipment/handwear/reasons-grasp.md)

## Bugs

- Unlike other temporary hit points, the temporary HP granted by **Ever Vigilant** disappears at the end of combat. This limitation is not stated in the description.
