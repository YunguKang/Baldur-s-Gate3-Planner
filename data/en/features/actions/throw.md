---
id: throw
title_en: Throw
section: features/actions
source_url: https://bg3.wiki/wiki/Throw
source_revision: 428492
source_lastmod: '2026-11-29T20:06:05Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Ranged unarmed attacks
- Actions
- Bugs
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Ranged Unarmed Attack Roll
  - 'Range: 18 m (60 ft)'
---

# Throw

**Throw** is a common [Action](../../core-rules/resources.md) which allows the user to throw certain [Weapons](../../equipment/weapons/weapons.md), [Consumables](../../items/consumables/consumables.md), environmental objects, and even other creatures.

## Description

Throw a character or item from the world or your inventory.

Your [Strength](../../core-rules/abilities/strength.md) affects how much weight you can throw. Heavier items deal more damage.

The damage of weapons with the [thrown](../../equipment/weapon-properties/thrown.md) property is the same as the weapon's melee damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage
- **Details**
  - Ranged Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)

The range depends on the weight of the object, see below. Range for picking up objects from the ground is AoE: 1 m (3 ft) Radius

- Damage:
  - For weapons with the [Thrown](../../equipment/weapon-properties/thrown.md) property, the damage and damage type are the same as the weapon's melee damage.
  - For other objects and creatures, damage is determined by the weight[1] of the object being thrown:
    - Light objects, under Weight: 10 kg (20 lb):<br>1 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage
    - Medium objects, Weight: 10 kg (20 lb) - 50 kg / 100 lb:<br>1d4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage
    - Heavy objects, over Weight: 50 kg (100 lb):<br>2d4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage
- If the thrown object or creature is over half the target's weight, the target is knocked back 2 m (7 ft).[1]
- If the thrown object or creature is heavier than the target, the target becomes [Prone](../../conditions/prone.md) (*no* saving throw).[1]
- A thrown creature always lands [Prone](../../conditions/prone.md) (*no* saving throw).
- Throwing a creature requires a successful [Athletics](../../core-rules/skills/athletics.md) check, using the same DC as when [shoving a creature](shove.md), except the check is not made at advantage when hidden.

## Range

The range of the Throw attack depends on the object's weight in kilograms and the thrower's Strength ability, according to the following formula:[2]

round(3+15⋅15⋅Strength2−Weight2⋅Weight)

The formula's output is adjusted to 3 meters if it would have been lower and 18 meters if it would have been higher.

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## Notes

- Throw is an explicitly defined action with an exhaustive list of interactions in the game's code. Throw is its own type of action, separate from weapon attacks, even when used with [Thrown](../../equipment/weapon-properties/thrown.md) weapons. [Weapon actions](weapon-actions.md) are explicitly defined to work with weapon attacks, and so cannot be used with Throw. Another major consequence of this is that thrown weapons do not trigger most 'on-hit' passives, except for those mentioned below. In addition, thrown weapons do not apply any innate extra damage (e.g., the 1d4 [Radiant](../../core-rules/damage-types/radiant.md) damage from the [Shining Staver-of-Skulls](../../equipment/weapons/shining-staver-of-skulls.md)) or any damage from [coatings](../../items/consumables/coatings.md) or [dipping](dip.md).
  - The following interactions are explicitly coded to work with Throw:
    - [Slinging Shoes](../../equipment/footwear/slinging-shoes.md) deal an additional 2d4 [Psychic](../../core-rules/damage-types/psychic.md) damage when thrown, even on a miss.
    - [Nyrulna](../../equipment/weapons/nyrulna.md) deals 3d4 [Thunder](../../core-rules/damage-types/thunder.md) damage in a 6 m (20 ft) blast when thrown, even on a miss.
    - [Lightning Jabber](../../equipment/weapons/lightning-jabber.md) deals an additional 1d4 [Lightning](../../core-rules/damage-types/lightning.md) damage when thrown, even on a miss.
    - [Boo](../../creatures/boo.md) can [Blind](../../conditions/blinded.md) a target that fails a [DC](../../core-rules/dice-rolls.md) 15 [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) when thrown, though the duration lasts for less than one full combat round, ending at the start of the Blinded target's [turn](../../core-rules/turn-based-mode.md).
    - A [dwarf](../../races/dwarf.md) throwing the [Dwarven Thrower](../../equipment/weapons/dwarven-thrower.md) deals an additional 1d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage to targets of Medium [size](../../core-rules/creature-size.md) or smaller. For targets larger than Medium, this damage increases to 2d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md).
    - Creatures marked with [Hunter's Mark](../../spells/level-1/hunters-mark.md) take an additional 1d6 [Weapon](../../equipment/weapons/weapons.md) damage when hit by a thrown weapon from the spell's caster.
    - All variants of [Elemental Cleaver](elemental-cleaver.md) infuse a weapon so that it deals an additional 1d6 of the chosen elemental damage type when thrown.
    - Throwing a [Burning](../../conditions/burning.md) object at a target sets the thrower on fire, even on a miss. However, this does not occur if the thrown object impacts only the ground.
  - The [Ring of Flinging](../../equipment/rings/ring-of-flinging.md) and [Gloves of Uninhibited Kushigo](../../equipment/handwear/gloves-of-uninhibited-kushigo.md) provide an additional 1d4 [Weapon](../../equipment/weapons/weapons.md) damage to all Throw attacks.
  - Any boosts to weapon damage that do *not* check for melee or weapon attack rolls *are* applied to thrown weapon attacks. Examples include the [Caustic Band](../../equipment/rings/caustic-band.md), [Helldusk Gloves](../../equipment/handwear/helldusk-gloves.md), [Rage](rage.md), [Crusader's Mantle](../../spells/level-3/crusaders-mantle.md), etc.
- A creature can throw items and other creatures weighing up to 0.2⋅STR2 kg.[3] For example, with a [Strength](../../core-rules/abilities/strength.md) score of 18, the weight limit for Throw is 64.8 kg (129.6 lb).
  - It requires a Strength of at least 20 to pick up a Medium humanoid (75 kg (150 lb)).
- Throw triggers [Extra Attack](../passive/extra-attack.md) and can be used without an [Action](../../core-rules/resources.md) after triggering Extra Attack.
- [Berserker](../../classes/subclasses/berserker.md) Barbarians have the improved throwing ability [Enraged Throw](enraged-throw.md).
- The [Tavern Brawler](../passive/tavern-brawler.md) feat significantly improves throwing damage.
- Throw can trigger a [Sneak Attack](sneak-attack-reaction.md) reaction when using weapons with the [Finesse](../../equipment/weapon-properties/finesse.md) property. The damage type is that of the ranged weapon equipped in the main hand (usually [Piercing](../../core-rules/damage-types/piercing.md)). It does not trigger if no ranged weapon is equipped.
- Thrown objects and creatures take [falling damage](../../core-rules/falling-damage.md) (and can inflict crushing damage) if thrown from a sufficient height.
- [Bound Weapons](../../conditions/bound-weapon.md) return to their wielder when thrown, but do *not* receive the Thrown property if they do not already have it.
- Throwing a [homing weapon](../../equipment/sets/homing-weapons.md) or Bound Weapon from a character's inventory causes them to equip it to their main hand without expending an action.

## Bugs

- A creature killed by a Thrown weapon on high ground may not grant experience upon their death if they do not die from the Throw attack itself, but instead from the crushing damage of the weapon falling; in this case, the game treats the killed target as if they were killed by a neutral entity rather than the attacker.
  - This also applies to thrown [Torchs](../../equipment/weapons/torch.md).

## Footnotes

1. ↑ 1.0 1.1 1.2 The weight of living creatures is not influenced by items equipped or inside their inventory; it is connected to their [size](../../core-rules/creature-size.md), and can be seen by clicking *"Examine -> Detailed Info"* and looking under *"Weight:"*.
2. ↑ The parameters are determined by `ThrowDistanceMin`, `ThrowDistanceMax`, `ThrowWeightMultiplier`, and `ThrowStrengthCapMultiplier`, defined in `Public/Shared/Stats/Generated/Data/Data.txt`.
3. ↑ From the definition of `CanImprovisedWeaponWeight()` in `Scripts/thoth/helpers/CommonConditions.khn`.
