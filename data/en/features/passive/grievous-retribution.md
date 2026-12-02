---
id: grievous-retribution
title_en: Grievous Retribution
section: features/passive
source_url: https://bg3.wiki/wiki/Grievous_Retribution
source_revision: 432615
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Violence_ViolenceOnDamaged_Passive
properties:
  _: 'Recharge: Per turn'
---

# Grievous Retribution

**Grievous Retribution** is a passive feature that penalizes enemies that strike you.

## Description

When an enemy damages the wearer, the wearer gains [Wrath](../../conditions/wrath.md) for 2 turns.

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`MAG_Violence_ViolenceOnDamaged_Passive`

Property flags: OncePerTurn

Stats functor context: `OnDamaged`

## Condition: Wrath

**[Wrath](../../conditions/wrath.md)**

Duration: 2 turns

- You have a +1 bonus to damage with melee weapons for every turn this condition has remaining.

## How to learn

Granted by the equipment:

- [Bloodguzzler Garb](../../equipment/armour/bloodguzzler-garb.md)
- [Cloth Armour](../../equipment/armour/cloth-armour.md)

## Bugs

- The in game tooltip incorrectly states Grievous Retribution grants 1 turn of Wrath; it actually grants 2 turns of the condition.
