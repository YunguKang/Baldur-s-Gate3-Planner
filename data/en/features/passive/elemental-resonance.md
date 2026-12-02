---
id: elemental-resonance
title_en: Elemental Resonance
section: features/passive
source_url: https://bg3.wiki/wiki/Elemental_Resonance
source_revision: 432499
source_lastmod: '2026-11-28T13:23:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- UND_SocietyOfBrilliance_ResonanceStaff_Passive
properties:
  _: 'Recharge: Per attack'
---

# Elemental Resonance

**Elemental Resonance** is a passive feature that grants you resistance to the same damage type you deal.

## Description

If the wielder deals [Acid](../../core-rules/damage-types/acid.md), [Fire](../../core-rules/damage-types/fire.md), [Lightning](../../core-rules/damage-types/lightning.md), [Radiant](../../core-rules/damage-types/radiant.md), or [Necrotic](../../core-rules/damage-types/necrotic.md) damage, it becomes resistant to that damage type for 2 turns.

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`UND_SocietyOfBrilliance_ResonanceStaff_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Resistant to Acid Damage (Creation's Echo)

**[Resistant to Acid Damage](https://bg3.wiki/wiki/Resistant_to_Acid_Damage_(Creation's_Echo))**

Duration: 2 turns

- Acid damage against this entity is halved.

## Condition: Resistant to Fire Damage (Creation's Echo)

**[Resistant to Fire Damage](https://bg3.wiki/wiki/Resistant_to_Fire_Damage_(Creation's_Echo))**

Duration: 2 turns

- Fire damage against this entity is halved.

## Condition: Resistant to Lightning Damage (Creation's Echo)

**[Resistant to Lightning Damage](https://bg3.wiki/wiki/Resistant_to_Lightning_Damage_(Creation's_Echo))**

Duration: 2 turns

- Lightning damage against this entity is halved.

## Condition: Resistant to Necrotic Damage

**[Resistant to Necrotic Damage](https://bg3.wiki/wiki/Resistant_to_Necrotic_Damage)**

Duration: 2 turns

- Necrotic damage against this entity is halved.

## Condition: Resistant to Radiant Damage

**[Resistant to Radiant Damage](https://bg3.wiki/wiki/Resistant_to_Radiant_Damage)**

Duration: 2 turns

- Radiant damage against this entity is halved.

## How to learn

Granted by the weapons:

- [Creation's Echo](../../equipment/weapons/creations-echo.md)

## Notes

- Elemental Resonance only triggers when damaging creatures, not objects, and only one resistance effect may be present on the character at a time.

## Bugs

- The resistance effect from Elemental Resonance overwrites and replaces any existing [elixir](../../items/consumables/elixirs.md) effect on the character due to having the same [stack ID](../../core-rules/conditions.md).
