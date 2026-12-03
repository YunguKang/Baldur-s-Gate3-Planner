---
id: deadly-derivation
title_en: Deadly Derivation
section: features/passive
source_url: https://bg3.wiki/wiki/Deadly_Derivation
source_revision: 432242
source_lastmod: '2026-11-28T13:24:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Poison_InflictPoisonHealSelf_Cloak_Passive
---

# Deadly Derivation

**Deadly Derivation** is a passive feature that heals the wearer a little when they poison a foe.

## Description

When you [Poison](../../conditions/poisoned.md) a foe, heal yourself for 1d4 [Hit Points](../../core-rules/hit-points.md).

## Technical details

UID

`MAG_Poison_InflictPoisonHealSelf_Cloak_Passive`

Stats functor context: `OnStatusApply`

## How to learn

Granted by the equipment:

- [Derivation Cloak](../../equipment/cloaks/derivation-cloak.md)

## Notes

- There are four **Poisoned** conditions reusing the same icon, which can be confusing. The most general one is [Poisoned](../../conditions/poisoned.md), and it's the only one considered by this passive. That means there will be no healing via the following similar conditions:
  - [Poisoned (Basic Poison)](../../conditions/poisoned-basic-poison.md) condition caused by a weapon coated in [Basic Poison](../../items/consumables/basic-poison.md). But the same item when thrown generates a [Poison Cloud](../../core-rules/surfaces/poison-cloud.md), which can cause the correct Poisoned condition, triggering this passive.
  - [Poisoned (Suspicious Poison)](../../conditions/poisoned-suspicious-poison.md) condition caused by drinking or throwing [Suspicious Poison](../../items/other/suspicious-poison.md).
  - [Poisoned (Spider Meat)](../../conditions/poisoned-spider-meat.md) condition caused by consuming [Spider meat](../../meta/spider-meat.md).
- This passive has great synergy when combined with [Poisoner's Gloves](../../equipment/handwear/poisoners-gloves.md) and [Broodmother's Revenge](../../equipment/amulets/broodmothers-revenge.md). Every attack can cause **Poisoned**, healing the character and refreshing the poison coating.
