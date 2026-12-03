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

When one of your [cantrips](../../spells/lists/list-of-cantrips.md) deals [Acid](../../core-rules/damage-types/acid.md), [Cold](../../core-rules/damage-types/cold.md), [Fire](../../core-rules/damage-types/fire.md), [Lightning](../../core-rules/damage-types/lightning.md), or [Thunder](../../core-rules/damage-types/thunder.md) damage, add your [Spellcasting Modifier](../../spells/spells.md) to the damage dealt.

## Technical details

UID

`MAG_ElementalGish_CantripBooster_Amulet_Passive`

Boost context: `OnCreate`

## How to learn

Granted by the equipment:

- [Necklace of Elemental Augmentation](../../equipment/amulets/necklace-of-elemental-augmentation.md)

## Notes

- Elemental Augmentation functions by checking the cantrip being cast for a specific `DamageType` flag (such as `Fire` or `Lightning`) rather than the *actual* [damage type](../../core-rules/damage.md) listed for the cantrip or the damage type dealt when hitting a target. This means that 'added' damage – such as that from [Lightning Charges](../../conditions/lightning-charges.md) – does not trigger the necklace's effect, because these external bonuses lack the necessary flags. Consequently, the necklace only works with cantrips which natively deal the correct damage types, and does not work with cantrips which erroneously lack a `DamageType` flag, like [Booming Blade](../../spells/level-0/booming-blade.md).
  - There are no cantrips in the game with a `DamageType` of `Thunder`.
- Elemental Augmentation stacks with the [Elemental Affinity: Damage](elemental-affinity-damage.md) feature for most [Draconic Bloodline](../../classes/subclasses/draconic-bloodline.md) [Sorcerers](../../classes/sorcerer.md) (except for those with green dragon ancestry, which increases Poison damage). In this case, the wearer's Charisma modifier is added to the damage of the relevant cantrips twice.
- When multiclassing, Elemental Augmentation uses the [spellcasting ability modifier](../../spells/spells.md) of the *last* class added, not necessarily the spellcasting ability of the class which granted the cantrip.
  - The minimum additional damage is 1, even if the character's spellcasting ability modifier is less than 1.
- [Hellflame Cleave](../../spells/level-0/hellflame-cleave.md) deals two instances of damage, which *both* receive the bonus damage from Elemental Augmentation.
- The following cantrips receive bonus damage from Elemental Augmentation:

| Name | Level | Level | Cast time | Duration | Range/Area | Attack/Save | Damage/Effect |
|---|---|---|---|---|---|---|---|
| [Acid Splash](../../spells/level-0/acid-splash.md) | C |  | Action | - | 18 m (60 ft)<br> 2 m (7 ft) Radius | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | 1d6 [Acid](../../core-rules/damage-types/acid.md) |
| [Activate Witch Bolt](../../spells/level-0/activate-witch-bolt.md) | C |  | Action | - | 30 m (100 ft) | - | 1d12 [Lightning](../../core-rules/damage-types/lightning.md) |
| [Ensnaring Shock](../../spells/level-0/ensnaring-shock.md) | C |  | Bonus Action | 4 turns | 18 m (60 ft) | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | 1d4 [Lightning](../../core-rules/damage-types/lightning.md) |
| [Fire Bolt](../../spells/level-0/fire-bolt.md) | C |  | Action | - | 18 m (60 ft) | - | 1d10 [Fire](../../core-rules/damage-types/fire.md) |
| [Firebolt?](../../spells/level-0/firebolt.md) | C |  | Action | - | 18 m (60 ft) | - | 1d10 [Fire](../../core-rules/damage-types/fire.md) |
| [Hellflame Cleave](../../spells/level-0/hellflame-cleave.md) | C |  | Action | 1 turn | 3 m (10 ft) Cone | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage<br>2d6 [Fire](../../core-rules/damage-types/fire.md) |
| [Produce Flame](../../spells/level-0/produce-flame.md) | C |  | Action | Until long rest | Self | - | 1d8 [Fire](../../core-rules/damage-types/fire.md) |
| [Produce Flame: Hurl](../../spells/level-0/produce-flame-hurl.md) | C |  | Action | - | 9 m (30 ft) | - | 1d8 [Fire](../../core-rules/damage-types/fire.md) |
| [Ray of Frost](../../spells/level-0/ray-of-frost.md) | C |  | Action | 1 turn | 18 m (60 ft) | - | 1d8 [Cold](../../core-rules/damage-types/cold.md) |
| [Rays of Fire (Cantrip)](../../spells/level-0/rays-of-fire-cantrip.md) | C |  | Action | - | 18 m (60 ft) | - | 3d6 [Fire](../../core-rules/damage-types/fire.md)<br>3d6 [Fire](../../core-rules/damage-types/fire.md)<br>3d6 [Fire](../../core-rules/damage-types/fire.md) |
| [Shocking Grasp](../../spells/level-0/shocking-grasp.md) | C |  | Action | 1 turn | 1.5 m (5 ft) | - | 1d8 [Lightning](../../core-rules/damage-types/lightning.md) |
