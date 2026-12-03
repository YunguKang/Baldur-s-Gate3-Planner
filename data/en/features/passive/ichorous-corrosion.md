---
id: ichorous-corrosion
title_en: Ichorous Corrosion
section: features/passive
source_url: https://bg3.wiki/wiki/Ichorous_Corrosion
source_revision: 445730
source_lastmod: '2026-11-28T13:26:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Acid_NoxiousFumes_Gloves_Passive
properties:
  _: 'Recharge: Per attack'
---

# Ichorous Corrosion

**Ichorous Corrosion** is a passive feature that applies noxious fumes on the user's targets when the user deals acid damage to them.

## Description

When the wearer deals [Acid](../../core-rules/damage-types/acid.md) damage, they also inflict [Noxious Fumes](../../conditions/noxious-fumes-acid-condition.md) on the target(s).

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Acid_NoxiousFumes_Gloves_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Noxious Fumes (acid, condition)

**[Noxious Fumes](../../conditions/noxious-fumes-acid-condition.md)**

Duration: 3 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Hostile creatures in a radius of 3 m (10 ft) take 1d4 [Acid](../../core-rules/damage-types/acid.md)[DRS](../../core-rules/damage-mechanics.md) damage.

## How to learn

Granted by the equipment:

- [Ichorous Gloves](../../equipment/handwear/ichorous-gloves.md)

## Notes

- Ichorous Corrosion is not triggered by the [Acid](../../core-rules/damage-types/acid.md) damage from [Fleshmelter Cloak](../../equipment/cloaks/fleshmelter-cloak.md).

## Bugs

- Despite the description stating it affects *targets*, Ichorous Corrosion only applies once per turn and thus only affects one target.
  - It also does not mention that it only has a *chance* to apply Noxious Fumes.
