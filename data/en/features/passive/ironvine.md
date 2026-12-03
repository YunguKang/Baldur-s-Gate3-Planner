---
id: ironvine
title_en: Ironvine
section: features/passive
source_url: https://bg3.wiki/wiki/Ironvine
source_revision: 432718
source_lastmod: '2026-11-28T13:24:35Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Druid_Ironvine_Shield_Passive
---

# Ironvine

**Ironvine** is a passive feature that automatically damages an attacker as long as you are using Shillelagh.

## Description

While the wielder is holding a weapon empowered with [Shillelagh](../../conditions/shillelagh-condition.md), and when they are hit by a melee attack, the attacker takes [Piercing](../../core-rules/damage-types/piercing.md) Damage equal to the wielder's [Wisdom](../../core-rules/abilities/wisdom.md) modifier.

## Technical details

UID

`MAG_Druid_Ironvine_Shield_Passive`

Stats functor context: `OnDamaged`

## How to learn

Granted by the equipment:

- [Ironvine Shield](../../equipment/shields/ironvine-shield.md)

## Notes

- **Ironvine** only activates if the wearer takes damage. For example when damage is reduced to 0 by [Arcane Ward](arcane-ward.md), no damage is done to the attacker.

## Bugs

- **Ironvine** activates on any attack, not just melee attacks.
