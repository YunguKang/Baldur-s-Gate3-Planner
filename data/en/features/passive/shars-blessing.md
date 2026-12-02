---
id: shars-blessing
title_en: Shar's Blessing
section: features/passive
source_url: https://bg3.wiki/wiki/Shar's_Blessing
source_revision: 433120
source_lastmod: '2026-11-28T13:24:14Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_SHA_SharBlessing_Spear_Passive
---

# Shar's Blessing

> Not to be confused with [Shar's Blessing (Spear of Night)](shars-blessing-spear-of-night.md)

**Shar's Blessing** is a passive feature that protects the wielder from all harmful effects while obscured.

## Description

You gain [Advantage](../../core-rules/advantage.md) on [Saving Throws](../../core-rules/saving-throws.md) while Lightly or Heavily [Obscured](../../core-rules/obscurity.md). This weapon deals an additional 1d6 damage to creatures that are Lightly or Heavily Obscured.

## Technical details

UID

`MAG_SHA_SharBlessing_Spear_Passive`

Boost context: `OnCreate`

Stats functor context: `OnCreate`, `OnObscurityChanged`

## Condition: Shar's Blessing: Barrier of Darkness

**[Shar's Blessing: Barrier of Darkness](https://bg3.wiki/wiki/Shar's_Blessing:_Barrier_of_Darkness)**

- You have an [Advantage](../../core-rules/advantage.md) on [Saving Throws](../../core-rules/saving-throws.md) while in darkness or dim light.

## How to learn

Granted by the weapons:

- [Shar's Spear of Evening](../../equipment/weapons/shars-spear-of-evening.md)

## Bugs

- Shar's Blessing adds its bonus damage to any weapon attacks against obscured creatures, not just attacks with this spear.
- The advantage on saving throws only applies to [Dexterity](../../core-rules/abilities/dexterity.md) saving throws.
