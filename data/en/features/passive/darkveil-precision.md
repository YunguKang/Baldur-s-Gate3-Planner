---
id: darkveil-precision
title_en: Darkveil Precision
section: features/passive
source_url: https://bg3.wiki/wiki/Darkveil_Precision
source_revision: 432237
source_lastmod: '2026-11-28T13:23:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Shadow_Blinding_Bow_Passive
---

# Darkveil Precision

**Darkveil Precision** is a passive feature that grants a bonus chance to hit while hidden in shadow.

## Description

While obscured in shadow, the wielder has a +1d4 bonus to their [ranged weapon attacks](../../core-rules/attacks.md).

## Technical details

UID

`MAG_Shadow_Blinding_Bow_Passive`

Stats functor context: `OnObscurityChanged`

## Condition: Darkveil Precision

**[Darkveil Precision](https://bg3.wiki/wiki/Darkveil_Precision_(condition))**

- As long as it remains obscured, the affected entity has a +1d4 bonus to ranged [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Granted by the weapons:

- [Least Expected](../../equipment/weapons/least-expected.md)

## Notes

- Darkveil Precision, when active, places a condition upon the wielder by the same name which has the following description: *"As long as it remains obscured, the affected entity has a +1d4 bonus to ranged Attack Rolls."* This may be confusing as it does not specify "ranged weapons" as the passive does, but the 1d4 bonus is indeed limited to ranged weapon attack rolls.

## Bugs

- Darkveil Precision is not automatically applied to the wielder when first equipped while already [Lightly Obscured](../../conditions/lightly-obscured.md) or [Heavily Obscured](../../conditions/heavily-obscured.md). The wielder must first either move to [Clear Area](../../conditions/clear-area.md) and back, or [Hide](../actions/hide.md).
