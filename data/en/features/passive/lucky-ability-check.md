---
id: lucky-ability-check
title_en: Lucky (ability check)
section: features/passive
source_url: https://bg3.wiki/wiki/Lucky_(ability_check)
source_revision: 438975
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
- Toggleable passive features
uids:
- Lucky
properties:
  _: Toggleable
---

# Lucky (ability check)

> This article is about the toggleable passive that affects ability checks. For the passive that grants reactions to attack rolls and saving throws, see [Lucky (reactions)](lucky-reactions.md). For the feat, see [Lucky (feat)](https://bg3.wiki/wiki/Lucky_(feat)).

**Lucky** is a [passive feature](../../core-rules/passive-feature.md) granted by the [feat](../../feats/feats.md) of the same name. It grants the ability to spend a [Luck Point](../../core-rules/luck-point.md) to gain [Advantage](../../core-rules/advantage.md) on an ability check.

## Description

You can use a [Luck Point](../../core-rules/luck-point.md) to gain [Advantage](../../core-rules/advantage.md) on your next [ability check](../../core-rules/abilities.md).

## Properties

- **Details**

- Toggleable

## Technical details

UID

`Lucky`

Property flags: IsToggled, ToggledDefaultAddToHotbar

Enabled context: `OnAbilityCheck`, `OnInterruptUsed`, `OnLongRest`, `OnShortRest`

Stats functor context: `OnAbilityCheck`

Toggle off context: `OnAbilityCheck`

## How to learn

Granted by the feats: [Lucky (feat)](https://bg3.wiki/wiki/Lucky_(feat))

## Notes

- This passive stacks with the racial passive feature [Halfling Luck](halfling-luck.md).
- This passive is not listed on character sheets.

## Bugs

- Due to the way this passive is granted, it defaults to "off" and cannot be toggled "on" the very first time it is acquired until *after* the character has first made an ability check, has used a reaction, has used a short rest, or has taken a long rest.
