---
id: fiendish-fire
title_en: Fiendish Fire
section: features/passive
source_url: https://bg3.wiki/wiki/Fiendish_Fire
source_revision: 432559
source_lastmod: '2026-11-28T13:23:45Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_WYR_Hellrider_Longbow_Passive
properties:
  _: 'Recharge: Per turn'
---

# Fiendish Fire

**Fiendish Fire** is a passive feature that can reveal enemies and make them easier to hit.

## Description

Once per turn, a creature hit by this weapon will possibly be afflicted with [Faerie Fire](../../conditions/faerie-fire-condition.md).

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`MAG_WYR_Hellrider_Longbow_Passive`

Property flags: OncePerTurn

Stats functor context: `OnDamage`

## Condition: Faerie Fire

**[Faerie Fire](../../conditions/faerie-fire-condition.md)**

Duration: 1 turn

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Shedding dim light. Incoming attacks have [Advantage](../../core-rules/advantage.md). Cannot be [Invisible](../../core-rules/conditions.md).

## How to learn

Granted by the weapons:

- [Hellrider Longbow](../../equipment/weapons/hellrider-longbow.md)

## Notes

- Faerie Fire condition is only applied for one turn, and is removed at the start of the target's next turn, effectively being useful only on the turn it is applied.

## Bugs

- While the Fiendish Fire saving throw triggers on all damage dealt by the wielder (including spells and other weapons), the effect is actually applied only if the damage originates from this specific weapon. If the target fails the save against a spell or a different melee attack, the status effect will not be inflicted.
