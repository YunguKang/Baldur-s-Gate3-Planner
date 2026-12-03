---
id: warding-hands
title_en: Warding Hands
section: features/passive
source_url: https://bg3.wiki/wiki/Warding_Hands
source_revision: 433432
source_lastmod: '2026-11-28T13:26:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Paladin_LayOnHandsSupport_Gloves_Passive
---

# Warding Hands

**Warding Hands** is a passive feature that automatically grants heroism when [Paladins](../../classes/paladin.md) channel their oath.

## Description

When you use your [Channel Oath Charge](../other/channel-oath-charge.md) spells, you gain [Heroism](../../conditions/heroism-condition.md).

## Technical details

UID

`MAG_Paladin_LayOnHandsSupport_Gloves_Passive`

Stats functor context: `OnAttack`

## Condition: Heroism

**[Heroism](../../conditions/heroism-condition.md)**

Duration: 10 turns

- Can't be [Frightened](../../conditions/technical/frightened-status-group.md).
- Receive 5 [temporary hit points](../../core-rules/hit-points.md) per turn.

## How to learn

Granted by the equipment:

- [Gloves of Heroism](../../equipment/handwear/gloves-of-heroism.md)
- [Gloves of Succour](../../equipment/handwear/gloves-of-succour.md) *(legacy)*

## Notes

- "Channel Oath spells" includes all of the various [Paladin](../../classes/paladin.md) [Channel Oath](../other/channel-oath-charge.md) *abilities*, which are generally not considered "spells" in D&D terminology. However, this does not include Oath *Spells* (the subclass-specific spells which are always prepared for a Paladin).
