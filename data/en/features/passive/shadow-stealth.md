---
id: shadow-stealth
title_en: Shadow Stealth
section: features/passive
source_url: https://bg3.wiki/wiki/Shadow_Stealth
source_revision: 449129
source_lastmod: '2026-11-28T13:26:43Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- ShadowStealth
---

# Shadow Stealth

**Shadow Stealth** is a passive feature that allows its user to avoid [Opportunity Attacks](opportunity-attack.md) when [obscured](../../core-rules/obscurity.md).

## Description

While Lightly or Heavily Obscured, this creature does not provoke opportunity attacks when they move away from a foe.

## Technical details

UID

`ShadowStealth`

Property flags: Highlighted

Stats functor context: `OnMovedDistance`, `OnObscurityChanged`

## How to learn

Used by creatures:

- [Justiciar Soulhunter](../../creatures/justiciar-soulhunter.md)

## Bugs

- This passive provides no actual benefit, as `SLIPPERY_SHADOWS`, the condition it is supposed to apply, does not exist in the game code.
