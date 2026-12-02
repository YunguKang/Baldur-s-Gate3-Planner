---
id: chilling-counter
title_en: Chilling Counter
section: features/passive
source_url: https://bg3.wiki/wiki/Chilling_Counter
source_revision: 432169
source_lastmod: '2026-11-28T13:23:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_FrostTalon_ChillingCounter_Passive
---

# Chilling Counter

**Chilling Counter** is a passive feature which chills a creature that misses you with an attack.

## Description

When a creature misses you with an attack, it receives [Chilled](../../conditions/chilled.md) for 2 turns.*[See: Bugs]*

## Technical details

UID

`MAG_FrostTalon_ChillingCounter_Passive`

Stats functor context: `OnAttacked`

## Condition: Chilled

**[Chilled](../../conditions/chilled.md)**

Duration: 2 turns

- Affected entity is [vulnerable](../../core-rules/resistances.md) to [Cold](../../core-rules/damage-types/cold.md) damage and [resistant](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage.
- Applying [Wet](../../conditions/wet.md) to a chilled entity will make it [Frozen](../../conditions/frozen.md) for Duration: 1 turn.

## How to learn

Granted by the weapons:

- [Cold Snap](../../equipment/weapons/cold-snap.md)

## Bugs

- The in-game description for Chilling Counter says there is a [DC](../../core-rules/dice-rolls.md) 13 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md), but in fact there is no saving throw to avoid the effect; chilled is applied on every missed attack.
