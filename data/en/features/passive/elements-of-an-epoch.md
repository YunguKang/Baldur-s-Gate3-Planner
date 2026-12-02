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

Depending on what kind of damage this weapon does, it also inflicts: [Acid](https://bg3.wiki/wiki/Acid_(condition)) condition, [Chilled](https://bg3.wiki/wiki/Chilled) condition, or [Burning](https://bg3.wiki/wiki/Burning) condition.

## Technical details

UID

`MAG_BG_OfAges_Flail_Passive`

Stats functor context: `OnDamage`

## Condition: Acid

**[Acid](https://bg3.wiki/wiki/Acid_(condition))**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 13)

- Reduces [Armour Class](https://bg3.wiki/wiki/Armour_Class) by 2.

## Condition: Chilled

**[Chilled](https://bg3.wiki/wiki/Chilled)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 13)

- Affected entity is [vulnerable](https://bg3.wiki/wiki/Vulnerable) to [Cold](https://bg3.wiki/wiki/Cold) damage and [resistant](https://bg3.wiki/wiki/Resistant) to [Fire](https://bg3.wiki/wiki/Fire) damage.
- Applying [Wet](https://bg3.wiki/wiki/Wet) to a chilled entity will make it [Frozen](https://bg3.wiki/wiki/Frozen) for Duration: 1 turn.

## Condition: Burning

**[Burning](https://bg3.wiki/wiki/Burning)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 13)

- Takes 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage per turn.

## How to learn

Granted by the weapons:

- [Flail of Ages](https://bg3.wiki/wiki/Flail_of_Ages)

## Notes

- Multiple conditions from Elements of an Epoch can be applied each hit if the weapon does multiple types of elemental damage. For example, [Acid](https://bg3.wiki/wiki/Acid) damage can be added with the [Caustic Band](https://bg3.wiki/wiki/Caustic_Band) or [Fire](https://bg3.wiki/wiki/Fire) damage can be added by [Dipping](https://bg3.wiki/wiki/Dip) the weapon in fire. However, the [Burning](https://bg3.wiki/wiki/Burning) and [Chilled](https://bg3.wiki/wiki/Chilled) conditions are mutually exclusive. Applying one removes the other so combining [Fire](https://bg3.wiki/wiki/Fire) and [Cold](https://bg3.wiki/wiki/Cold) damage on the flail is counterproductive.
- Each condition has its own [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 13 [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw).
