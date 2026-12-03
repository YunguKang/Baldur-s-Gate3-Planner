---
id: hunters-camouflage
title_en: Hunter's Camouflage
section: features/passive
source_url: https://bg3.wiki/wiki/Hunter's_Camouflage
source_revision: 432652
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
uids:
- LOW_Houndmaster_HuntersCamouflage_Hardcore
properties:
  Details: 'Cost: Reaction'
---

# Hunter's Camouflage

This passive increases the user's defense after they receive damage, at the expense of their reaction.

## Description

After receiving damage, the creature immediately uses their [reaction](../../core-rules/resources.md) to [Blur](../../spells/level-2/blur.md)

## Properties

- **Details**: Cost: [Reaction](../../core-rules/resources.md)

## Technical details

UID

`LOW_Houndmaster_HuntersCamouflage_Hardcore`

Property flags: Highlighted

Stats functor context: `OnDamaged`

## Condition: Blurred

**[Blurred](../../conditions/blurred.md)**

Duration: 1 turn

- Attackers have [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) against this creature, unless they do not rely on sight or can see through illusions.

## How to learn

Used by creatures:

- [Gordis](../../creatures/gordis.md), [Pol](../../creatures/pol.md), [Rocky](../../creatures/rocky.md), [Zina](../../creatures/zina.md)

## Notes

- This feature is only present on [Tactician](../../core-rules/difficulty.md) difficulty.
