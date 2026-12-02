---
id: stealthy-critical
title_en: Stealthy Critical
section: features/passive
source_url: https://bg3.wiki/wiki/Stealthy_Critical
source_revision: 433286
source_lastmod: '2026-11-28T13:24:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Critical_Hiding_ReduceCriticalRange_Passive
---

# Stealthy Critical

**Stealthy Critical** is a passive feature that increases the wearer's critical chance when hiding.

## Description

While [Hiding](../../conditions/hiding.md), the number you need to [roll](../../core-rules/attacks.md) a [Critical Hit](../../core-rules/critical-hit.md) while attacking is reduced by 1. This effect can stack.

## Technical details

UID

`MAG_Critical_Hiding_ReduceCriticalRange_Passive`

Stats functor context: `OnStatusApplied`

## Condition: Skilled Skullduggery

**[Skilled Skullduggery](https://bg3.wiki/wiki/Skilled_Skullduggery)**

- While hidden, the number the affected entity needs to [roll](../../core-rules/attacks.md) a [Critical Hit](../../core-rules/critical-hit.md) while attacking is reduced by 1. This effect can stack.

## How to learn

Granted by the equipment:

- [Shade-Slayer Cloak](../../equipment/cloaks/shade-slayer-cloak.md)

## Bugs

- The [Skilled Skullduggery](https://bg3.wiki/wiki/Skilled_Skullduggery) condition granted by **Stealthy Critical** remains even when the cloak is unequipped.
