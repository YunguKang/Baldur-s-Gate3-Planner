---
id: fancy-footwork
title_en: Fancy Footwork
section: features/passive
source_url: https://bg3.wiki/wiki/Fancy_Footwork
source_revision: 432543
source_lastmod: '2026-11-28T13:27:04Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
- Patch 8 content
uids:
- FancyFootwork
---

# Fancy Footwork

> For the achievement by the same name, see [Fancy Footwork](../../meta/achievements.md).

**Fancy Footwork** is a passive feature available to [Swashbuckler](../../classes/subclasses/swashbuckler.md) rogues which prevents the targets of their melee attacks from taking opportunity attacks against them.

## Description

If you make a melee attack against a target, that target can't make [Opportunity Attacks](opportunity-attack.md) against you for the rest of your turn.

## Technical details

UID

`FancyFootwork`

Property flags: Highlighted

Stats functor context: `OnAttack`

## How to learn

Classes:

- Class level 3: [Swashbuckler](../../classes/subclasses/swashbuckler.md)

## Notes

- This feature is similar to [Mobile: Evade Opportunity Attack](mobile-evade-opportunity-attack.md) granted by the [Mobile](mobile.md) feat.
- This passive still works if the attack misses.

## Bugs

- Enemies with the [War Caster](../../feats/feats.md) or [Polearm Master](../../feats/feats.md) feats still take Opportunity Attacks when otherwise affected by this feature.
- Due to a hidden technical condition that is applied to the target, this passive triggers effects such as [Coldbrim Chill](coldbrim-chill.md) from [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md).
