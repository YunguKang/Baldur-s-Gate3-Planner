---
id: elemental-augmentation
title_en: Elemental Augmentation
section: features/passive
source_url: https://bg3.wiki/wiki/Elemental_Augmentation
source_revision: 432496
source_lastmod: '2026-11-28T13:24:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_ElementalGish_CantripBooster_Amulet_Passive
---

# Elemental Augmentation

**Elemental Augmentation** is a passive feature which adds damage to the caster's elemental cantrips.

## Description

When one of your [cantrips](https://bg3.wiki/wiki/List_of_cantrips) deals [Acid](https://bg3.wiki/wiki/Acid), [Cold](https://bg3.wiki/wiki/Cold), [Fire](https://bg3.wiki/wiki/Fire), [Lightning](https://bg3.wiki/wiki/Lightning), or [Thunder](https://bg3.wiki/wiki/Thunder) damage, add your [Spellcasting Modifier](https://bg3.wiki/wiki/Spellcasting_Modifier) to the damage dealt.

## Technical details

UID

`MAG_ElementalGish_CantripBooster_Amulet_Passive`

Boost context: `OnCreate`

## How to learn

Granted by the equipment:

- [Necklace of Elemental Augmentation](https://bg3.wiki/wiki/Necklace_of_Elemental_Augmentation)

## Notes

- Elemental Augmentation functions by checking the cantrip being cast for a specific `DamageType` flag (such as `Fire` or `Lightning`) rather than the *actual* [damage type](https://bg3.wiki/wiki/Damage_type) listed for the cantrip or the damage type dealt when hitting a target. This means that 'added' damage – such as that from [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges) – does not trigger the necklace's effect, because these external bonuses lack the necessary flags. Consequently, the necklace only works with cantrips which natively deal the correct damage types, and does not work with cantrips which erroneously lack a `DamageType` flag, like [Booming Blade](https://bg3.wiki/wiki/Booming_Blade).
  - There are no cantrips in the game with a `DamageType` of `Thunder`.
- Elemental Augmentation stacks with the [Elemental Affinity: Damage](https://bg3.wiki/wiki/Elemental_Affinity:_Damage) feature for most [Draconic Bloodline](https://bg3.wiki/wiki/Draconic_Bloodline) [Sorcerers](https://bg3.wiki/wiki/Sorcerer) (except for those with green dragon ancestry, which increases Poison damage). In this case, the wearer's Charisma modifier is added to the damage of the relevant cantrips twice.
- When multiclassing, Elemental Augmentation uses the [spellcasting ability modifier](https://bg3.wiki/wiki/Spells#Item_spellcasting_ability) of the *last* class added, not necessarily the spellcasting ability of the class which granted the cantrip.
  - The minimum additional damage is 1, even if the character's spellcasting ability modifier is less than 1.
- [Hellflame Cleave](https://bg3.wiki/wiki/Hellflame_Cleave) deals two instances of damage, which *both* receive the bonus damage from Elemental Augmentation.
- The following cantrips receive bonus damage from Elemental Augmentation:

| Name | Level | Level | Cast time | Duration | Range/Area | Attack/Save | Damage/Effect |
|---|---|---|---|---|---|---|---|
| [Acid Splash](https://bg3.wiki/wiki/Acid_Splash) | C |  | Action | - | 18 m (60 ft)<br> 2 m (7 ft) Radius | [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) | 1d6 [Acid](https://bg3.wiki/wiki/Acid) |
| [Activate Witch Bolt](https://bg3.wiki/wiki/Activate_Witch_Bolt) | C |  | Action | - | 30 m (100 ft) | - | 1d12 [Lightning](https://bg3.wiki/wiki/Lightning) |
| [Ensnaring Shock](https://bg3.wiki/wiki/Ensnaring_Shock) | C |  | Bonus Action | 4 turns | 18 m (60 ft) | [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) | 1d4 [Lightning](https://bg3.wiki/wiki/Lightning) |
| [Fire Bolt](https://bg3.wiki/wiki/Fire_Bolt) | C |  | Action | - | 18 m (60 ft) | - | 1d10 [Fire](https://bg3.wiki/wiki/Fire) |
| [Firebolt?](https://bg3.wiki/wiki/Firebolt%3F) | C |  | Action | - | 18 m (60 ft) | - | 1d10 [Fire](https://bg3.wiki/wiki/Fire) |
| [Hellflame Cleave](https://bg3.wiki/wiki/Hellflame_Cleave) | C |  | Action | 1 turn | 3 m (10 ft) Cone | [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) | Normal weapon damage<br>2d6 [Fire](https://bg3.wiki/wiki/Fire) |
| [Produce Flame](https://bg3.wiki/wiki/Produce_Flame) | C |  | Action | Until long rest | Self | - | 1d8 [Fire](https://bg3.wiki/wiki/Fire) |
| [Produce Flame: Hurl](https://bg3.wiki/wiki/Produce_Flame:_Hurl) | C |  | Action | - | 9 m (30 ft) | - | 1d8 [Fire](https://bg3.wiki/wiki/Fire) |
| [Ray of Frost](https://bg3.wiki/wiki/Ray_of_Frost) | C |  | Action | 1 turn | 18 m (60 ft) | - | 1d8 [Cold](https://bg3.wiki/wiki/Cold) |
| [Rays of Fire (Cantrip)](https://bg3.wiki/wiki/Rays_of_Fire_(Cantrip)) | C |  | Action | - | 18 m (60 ft) | - | 3d6 [Fire](https://bg3.wiki/wiki/Fire)<br>3d6 [Fire](https://bg3.wiki/wiki/Fire)<br>3d6 [Fire](https://bg3.wiki/wiki/Fire) |
| [Shocking Grasp](https://bg3.wiki/wiki/Shocking_Grasp) | C |  | Action | 1 turn | 1.5 m (5 ft) | - | 1d8 [Lightning](https://bg3.wiki/wiki/Lightning) |
