---
id: venomous-revenge
title_en: Venomous Revenge
section: features/passive
source_url: https://bg3.wiki/wiki/Venomous_Revenge
source_revision: 433418
source_lastmod: '2026-11-28T13:24:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Healer_HealSelfPoisonWeapon_Passive
---

# Venomous Revenge

**Venomous Revenge** is a passive feature that coats the wearer's weapons with poison whenever they are healed.

## Description

Whenever the wearer is healed, their weapon becomes coated in magic and deals an additional 1d6 [Poison](../../core-rules/damage-types/poison.md) damage.

## Technical details

UID

`MAG_Healer_HealSelfPoisonWeapon_Passive`

Stats functor context: `OnHealed`

## Condition: Dipped in Poison

**[Dipped in Poison](../../conditions/dipped-in-poison.md)**

Duration: 3 turns

- Weapon deals an additional 1d6 [Poison](../../core-rules/damage-types/poison.md) damage.

## How to learn

Granted by the equipment:

- [Broodmother's Revenge](../../equipment/amulets/broodmothers-revenge.md)

Used by creatures:

- [Kagha](../../creatures/kagha.md)

## Notes

- Venomous Revenge applies to both melee and ranged weapons, but, as with all poison [coatings](../../items/consumables/coatings.md), its effect does not work when a weapon is [Thrown](../../equipment/weapon-properties/thrown.md).
- The effect is triggered even with full health or when being picked up from a [Downed](../../conditions/downed.md) state.

- The effect is triggered by:
  - being targeted by any healing spell, like [Healing Word](../../spells/level-1/healing-word.md).
  - consuming any healing items, like a [Potion of Healing](../../items/consumables/potion-of-healing.md), a [Goodberry](../../items/consumables/goodberry-item.md), or a [Raspberry](https://bg3.wiki/wiki/Raspberry).
  - all equipment with continuous regeneration effects: the [Helm of Balduran](../../equipment/headwear/helm-of-balduran.md) and [Ring of Regeneration](../../equipment/rings/ring-of-regeneration.md).
  - healing effects from the [Derivation Cloak](../../equipment/cloaks/derivation-cloak.md) and [Armour of Landfall](../../equipment/armour/armour-of-landfall.md).
  - healing from the class action [Lay on Hands](../actions/lay-on-hands.md)

- The effect is *not* triggered by:
  - Most self-healing effects from equipment: [Shattered Flail](../../equipment/weapons/shattered-flail.md), [Sword of Chaos](../../equipment/weapons/sword-of-chaos.md), [Woe](../../equipment/weapons/woe.md), [Robe of the Weave](../../equipment/armour/robe-of-the-weave.md), [Psionic Ward Armour](../../equipment/armour/psionic-ward-armour.md), [Vest of Soul Rejuvenation](../../equipment/armour/vest-of-soul-rejuvenation.md), [Circlet of Mental Anguish](../../equipment/headwear/circlet-of-mental-anguish.md), or [Wapira's Crown](../../equipment/headwear/wapiras-crown.md).
  - Healing from [Transfuse Health](../illithid-powers/transfuse-health.md).

- This effect interacts in the following ways with [dipping](../actions/dip.md) and coatings:
  - The effect overwrites [Dipped in Fire](https://bg3.wiki/wiki/Dipped_in_Fire) and vice versa.
  - The effect does not trigger for an already coated weapon (e.g. [Coated in Drow Poison](https://bg3.wiki/wiki/Coated_in_Drow_Poison)).
  - [Coatings](../../items/consumables/coatings.md) overwrite the effect.

## Bugs

- When triggered, an otherwise hidden technical condition by the same name ([Venomous Revenge](https://bg3.wiki/wiki/Venomous_Revenge_(condition))) is briefly displayed over the head of the affected character at the same time Dipped in Poison is. The technical condition is used to apply the Dipped in Poison condition to the affected character's weapons, and is otherwise not visible to the character.
