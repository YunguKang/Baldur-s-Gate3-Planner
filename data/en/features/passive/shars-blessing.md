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

> Not to be confused with [Shar's Blessing (Spear of Night)](https://bg3.wiki/wiki/Shar%27s_Blessing_(Spear_of_Night))

**Shar's Blessing** is a passive feature that protects the wielder from all harmful effects while obscured.

## Description

You gain [Advantage](https://bg3.wiki/wiki/Advantage) on [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) while Lightly or Heavily [Obscured](https://bg3.wiki/wiki/Obscured). This weapon deals an additional 1d6 damage to creatures that are Lightly or Heavily Obscured.

## Technical details

UID

`MAG_SHA_SharBlessing_Spear_Passive`

Boost context: `OnCreate`

Stats functor context: `OnCreate`, `OnObscurityChanged`

## Condition: Shar's Blessing: Barrier of Darkness

**[Shar's Blessing: Barrier of Darkness](https://bg3.wiki/wiki/Shar%27s_Blessing:_Barrier_of_Darkness)**

- You have an [Advantage](https://bg3.wiki/wiki/Advantage) on [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) while in darkness or dim light.

## How to learn

Granted by the weapons:

- [Shar's Spear of Evening](https://bg3.wiki/wiki/Shar%27s_Spear_of_Evening)

## Bugs

- Shar's Blessing adds its bonus damage to any weapon attacks against obscured creatures, not just attacks with this spear.
- The advantage on saving throws only applies to [Dexterity](https://bg3.wiki/wiki/Dexterity) saving throws.
