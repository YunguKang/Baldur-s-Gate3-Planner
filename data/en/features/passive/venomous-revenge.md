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

Whenever the wearer is healed, their weapon becomes coated in magic and deals an additional 1d6 [Poison](https://bg3.wiki/wiki/Poison) damage.

## Technical details

UID

`MAG_Healer_HealSelfPoisonWeapon_Passive`

Stats functor context: `OnHealed`

## Condition: Dipped in Poison

**[Dipped in Poison](https://bg3.wiki/wiki/Dipped_in_Poison)**

Duration: 3 turns

- Weapon deals an additional 1d6 [Poison](https://bg3.wiki/wiki/Poison) damage.

## How to learn

Granted by the equipment:

- [Broodmother's Revenge](https://bg3.wiki/wiki/Broodmother%27s_Revenge)

Used by creatures:

- [Kagha](https://bg3.wiki/wiki/Kagha)

## Notes

- Venomous Revenge applies to both melee and ranged weapons, but, as with all poison [coatings](https://bg3.wiki/wiki/Coatings), its effect does not work when a weapon is [Thrown](https://bg3.wiki/wiki/Thrown).
- The effect is triggered even with full health or when being picked up from a [Downed](https://bg3.wiki/wiki/Downed) state.

- The effect is triggered by:
  - being targeted by any healing spell, like [Healing Word](https://bg3.wiki/wiki/Healing_Word).
  - consuming any healing items, like a [Potion of Healing](https://bg3.wiki/wiki/Potion_of_Healing), a [Goodberry](https://bg3.wiki/wiki/Goodberry_(item)), or a [Raspberry](https://bg3.wiki/wiki/Raspberry).
  - all equipment with continuous regeneration effects: the [Helm of Balduran](https://bg3.wiki/wiki/Helm_of_Balduran) and [Ring of Regeneration](https://bg3.wiki/wiki/Ring_of_Regeneration).
  - healing effects from the [Derivation Cloak](https://bg3.wiki/wiki/Derivation_Cloak) and [Armour of Landfall](https://bg3.wiki/wiki/Armour_of_Landfall).
  - healing from the class action [Lay on Hands](https://bg3.wiki/wiki/Lay_on_Hands)

- The effect is *not* triggered by:
  - Most self-healing effects from equipment: [Shattered Flail](https://bg3.wiki/wiki/Shattered_Flail), [Sword of Chaos](https://bg3.wiki/wiki/Sword_of_Chaos), [Woe](https://bg3.wiki/wiki/Woe), [Robe of the Weave](https://bg3.wiki/wiki/Robe_of_the_Weave), [Psionic Ward Armour](https://bg3.wiki/wiki/Psionic_Ward_Armour), [Vest of Soul Rejuvenation](https://bg3.wiki/wiki/Vest_of_Soul_Rejuvenation), [Circlet of Mental Anguish](https://bg3.wiki/wiki/Circlet_of_Mental_Anguish), or [Wapira's Crown](https://bg3.wiki/wiki/Wapira%27s_Crown).
  - Healing from [Transfuse Health](https://bg3.wiki/wiki/Transfuse_Health).

- This effect interacts in the following ways with [dipping](https://bg3.wiki/wiki/Dip) and coatings:
  - The effect overwrites [Dipped in Fire](https://bg3.wiki/wiki/Dipped_in_Fire) and vice versa.
  - The effect does not trigger for an already coated weapon (e.g. [Coated in Drow Poison](https://bg3.wiki/wiki/Coated_in_Drow_Poison)).
  - [Coatings](https://bg3.wiki/wiki/Coatings) overwrite the effect.

## Bugs

- When triggered, an otherwise hidden technical condition by the same name ([Venomous Revenge](https://bg3.wiki/wiki/Venomous_Revenge_(condition))) is briefly displayed over the head of the affected character at the same time Dipped in Poison is. The technical condition is used to apply the Dipped in Poison condition to the affected character's weapons, and is otherwise not visible to the character.
