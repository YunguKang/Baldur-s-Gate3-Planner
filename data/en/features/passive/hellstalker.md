---
id: hellstalker
title_en: Hellstalker
section: features/passive
source_url: https://bg3.wiki/wiki/Hellstalker
source_revision: 432640
source_lastmod: '2026-11-28T13:24:00Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Orthon_Hellfire_Crossbow_Passive
---

# Hellstalker

**Hellstalker** is a passive feature that can set your targets on fire if you are hiding.

## Description

Possibly inflict [Burning](../../conditions/burning.md) when hitting a creature with this weapon while [Hiding](../../conditions/hiding.md) or [Invisible](../../conditions/invisible.md).

## Technical details

UID

`MAG_Orthon_Hellfire_Crossbow_Passive`

Stats functor context: `OnDamage`

## Condition: Burning

**[Burning](../../conditions/burning.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)

- Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Granted by the weapons:

- [Hellfire Hand Crossbow](../../equipment/weapons/hellfire-hand-crossbow.md)

## Bugs

- The saving throw for Hellstalker generally does not show in the combat log.
