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

> For the achievement by the same name, see [Fancy Footwork](https://bg3.wiki/wiki/Achievements#Fancy_Footwork).

**Fancy Footwork** is a passive feature available to [Swashbuckler](https://bg3.wiki/wiki/Swashbuckler) rogues which prevents the targets of their melee attacks from taking opportunity attacks against them.

## Description

If you make a melee attack against a target, that target can't make [Opportunity Attacks](https://bg3.wiki/wiki/Opportunity_Attacks) against you for the rest of your turn.

## Technical details

UID

`FancyFootwork`

Property flags: Highlighted

Stats functor context: `OnAttack`

## How to learn

Classes:

- Class level 3: [Swashbuckler](https://bg3.wiki/wiki/Swashbuckler)

## Notes

- This feature is similar to [Mobile: Evade Opportunity Attack](https://bg3.wiki/wiki/Mobile:_Evade_Opportunity_Attack) granted by the [Mobile](https://bg3.wiki/wiki/Mobile) feat.
- This passive still works if the attack misses.

## Bugs

- Enemies with the [War Caster](https://bg3.wiki/wiki/War_Caster) or [Polearm Master](https://bg3.wiki/wiki/Polearm_Master) feats still take Opportunity Attacks when otherwise affected by this feature.
- Due to a hidden technical condition that is applied to the target, this passive triggers effects such as [Coldbrim Chill](https://bg3.wiki/wiki/Coldbrim_Chill) from [Coldbrim Hat](https://bg3.wiki/wiki/Coldbrim_Hat).
