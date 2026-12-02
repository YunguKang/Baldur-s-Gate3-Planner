---
id: grit
title_en: Grit
section: features/passive
source_url: https://bg3.wiki/wiki/Grit
source_revision: 432619
source_lastmod: '2026-11-28T13:24:39Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_LowHP_BonusAction_Passive
---

# Grit

**Grit** is a passive feature that grants the wearer a bonus action if they are severely injured.

## Description

When the wearer has 50% [Hit Points](../../core-rules/hit-points.md) or less, they have an additional [Bonus Action](../../core-rules/resources.md).

## Technical details

UID

`MAG_LowHP_BonusAction_Passive`

Stats functor context: `OnDamaged`, `OnHealed`, `OnStatusApplied`, `OnStatusRemoved`

## Condition: Extra Bonus Action

**[Extra Bonus Action](https://bg3.wiki/wiki/Extra_Bonus_Action)**

Duration: 1 turn

- Grants an additional [Bonus Action](../../core-rules/resources.md) on this turn.

## How to learn

Granted by the equipment:

- [Helmet of Grit](../../equipment/headwear/helmet-of-grit.md)

## Notes

- [temporary hit points](../../core-rules/hit-points.md) are included in the calculation of total hit points required to activate Grit, including with the below listed bug.
  - For example, if the wearer has a hit point maximum of 90, Grit activates once their hit points are reduced to 45 or lower. If they are at 45 hit points and then receive 14 temporary hit points, their total hit points are now 59; Grit then deactivates and only reactivates once their total hit points fall to 45 or below once again.
- The additional [Bonus Action](../../core-rules/resources.md) granted by this helmet stacks with those from [other sources](../../lists/list-of-sources-of-additional-resources.md).

## Bugs

- Rather than only replenishing once per turn, Grit activates each time the wearer's total hit points are reduced to 50% or lower. Thus, it is possible for the wearer to gain multiple additional [bonus actions](../../core-rules/resources.md) in a turn by being healed above and then reduced again to 50% or less [Hit Points](../../core-rules/hit-points.md).
