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

When you [Poison](https://bg3.wiki/wiki/Poisoned) a foe, heal yourself for 1d4 [Hit Points](https://bg3.wiki/wiki/Hit_points).

## Technical details

UID

`MAG_Poison_InflictPoisonHealSelf_Cloak_Passive`

Stats functor context: `OnStatusApply`

## How to learn

Granted by the equipment:

- [Derivation Cloak](https://bg3.wiki/wiki/Derivation_Cloak)

## Notes

- There are four **Poisoned** conditions reusing the same icon, which can be confusing. The most general one is [Poisoned](https://bg3.wiki/wiki/Poisoned), and it's the only one considered by this passive. That means there will be no healing via the following similar conditions:
  - [Poisoned (Basic Poison)](https://bg3.wiki/wiki/Poisoned_(Basic_Poison)) condition caused by a weapon coated in [Basic Poison](https://bg3.wiki/wiki/Basic_Poison). But the same item when thrown generates a [Poison Cloud](https://bg3.wiki/wiki/Poison_Cloud), which can cause the correct Poisoned condition, triggering this passive.
  - [Poisoned (Suspicious Poison)](https://bg3.wiki/wiki/Poisoned_(Suspicious_Poison)) condition caused by drinking or throwing [Suspicious Poison](https://bg3.wiki/wiki/Suspicious_Poison).
  - [Poisoned (Spider Meat)](https://bg3.wiki/wiki/Poisoned_(Spider_Meat)) condition caused by consuming [Spider meat](https://bg3.wiki/wiki/Spider_meat).
- This passive has great synergy when combined with [Poisoner's Gloves](https://bg3.wiki/wiki/Poisoner%27s_Gloves) and [Broodmother's Revenge](https://bg3.wiki/wiki/Broodmother%27s_Revenge). Every attack can cause **Poisoned**, healing the character and refreshing the poison coating.
