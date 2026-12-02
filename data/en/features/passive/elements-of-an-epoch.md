---
id: elements-of-an-epoch
title_en: Elements of an Epoch
section: features/passive
source_url: https://bg3.wiki/wiki/Elements_of_an_Epoch
source_revision: 432502
source_lastmod: '2026-11-28T13:23:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_BG_OfAges_Flail_Passive
---

# Elements of an Epoch

**Elements of an Epoch** is a passive feature that inflicts a condition based on the elemental damage done.

## Description

Depending on what kind of damage this weapon does, it also inflicts: [Acid](../../conditions/acid-condition.md) condition, [Chilled](../../conditions/chilled.md) condition, or [Burning](../../conditions/burning.md) condition.

## Technical details

UID

`MAG_BG_OfAges_Flail_Passive`

Stats functor context: `OnDamage`

## Condition: Acid

**[Acid](../../conditions/acid-condition.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Reduces [Armour Class](../../core-rules/armour-class.md) by 2.

## Condition: Chilled

**[Chilled](../../conditions/chilled.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Affected entity is [vulnerable](../../core-rules/resistances.md) to [Cold](../../core-rules/damage-types/cold.md) damage and [resistant](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage.
- Applying [Wet](../../conditions/wet.md) to a chilled entity will make it [Frozen](../../conditions/frozen.md) for Duration: 1 turn.

## Condition: Burning

**[Burning](../../conditions/burning.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Granted by the weapons:

- [Flail of Ages](../../equipment/weapons/flail-of-ages.md)

## Notes

- Multiple conditions from Elements of an Epoch can be applied each hit if the weapon does multiple types of elemental damage. For example, [Acid](../../core-rules/damage-types/acid.md) damage can be added with the [Caustic Band](../../equipment/rings/caustic-band.md) or [Fire](../../core-rules/damage-types/fire.md) damage can be added by [Dipping](../actions/dip.md) the weapon in fire. However, the [Burning](../../conditions/burning.md) and [Chilled](../../conditions/chilled.md) conditions are mutually exclusive. Applying one removes the other so combining [Fire](../../core-rules/damage-types/fire.md) and [Cold](../../core-rules/damage-types/cold.md) damage on the flail is counterproductive.
- Each condition has its own [DC](../../core-rules/dice-rolls.md) 13 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md).
