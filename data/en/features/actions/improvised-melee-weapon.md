---
id: improvised-melee-weapon
title_en: Improvised Melee Weapon
section: features/actions
source_url: https://bg3.wiki/wiki/Improvised_Melee_Weapon
source_revision: 419709
source_lastmod: '2026-11-28T13:23:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Actions
- Sources of Bludgeoning damage
- Common actions
uids:
- Throw_ImprovisedWeapon
properties:
  Cost: Action
  Damage: Object Bludgeoning
  Details:
  - Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Improvised Melee Weapon

> See also: [Improvised Melee Weapon (Bonus Action)](https://bg3.wiki/wiki/Improvised_Melee_Weapon_(Bonus_Action))

**Improvised Melee Weapon** is a common [Action](../../core-rules/resources.md) that allows the user to improvise an attack by picking up an item or creature off the ground or from their inventory.

## Description

Pick up an item or creature and use it to make a melee attack.

Your [Strength](../../core-rules/abilities/strength.md) affects how much weight you can lift. Heavier items deal more damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Object [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

Range for picking up objects from the ground is AoE: 1 m (3 ft) Radius

- Damage:
  - For weapons with the [Thrown](../../equipment/weapon-properties/thrown.md) property, the damage roll and damage type is the same as the weapon's melee damage
  - For other objects and creatures, damage is determined by the targets weight[1] of the object being thrown:
    - Light objects: under Weight: 10 kg (20 lb):<br>1d4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage.
    - Medium objects: Weight: 10 kg (20 lb) - 50 kg / 100 lb:<br>2d4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage.
    - Heavy objects: over Weight: 50 kg (100 lb):<br>2d4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage.
- If the thrown object or creature is heavier than half the target's weight the target will be knocked back 2 m (7 ft).[1]
- If the thrown object or creature is heavier than the target's weight the target will become [Prone](../../conditions/prone.md) (no saving throw).[1]
- Throwing a creature will apply [Prone](../../conditions/prone.md) to that thrown creature (no saving throw).

## Technical details

UID

`Throw_ImprovisedWeapon`

Spell flags

AbortOnSecondarySpellRollFail, [AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), CombatLogSetSingleLineRoll, [IgnoreSilence](https://bg3.wiki/wiki/IgnoreSilence_(spell_flag)), [IgnoreVisionBlock](https://bg3.wiki/wiki/IgnoreVisionBlock_(spell_flag)), InventorySelection, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), PickupEntityAndMove, [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## Notes

- A creature can pick up items and other creatures weighing up to 0.2⋅Strength2 kg[2]. For example, with a [Strength](../../core-rules/abilities/strength.md) score of 18, the weight limit for Improvised Weapon is Weight: 64.8 kg (129.6 lb).
  - It requires a Strength of at least 20 to pick up a normal humanoid (Weight: 75 kg (150 lb)).
- Triggers [Extra Attack](../passive/extra-attack.md).
- Can be done as a free attack after triggering Extra Attack.
- [Berserker](../../classes/subclasses/berserker.md) can do this as a bonus action via [Improvised Melee Weapon (Bonus Action)](https://bg3.wiki/wiki/Improvised_Melee_Weapon_(Bonus_Action)).
- **Improvised Melee Weapon** counts as a melee unarmed attack.
  - The [Tavern Brawler](../passive/tavern-brawler.md) feat improves Improvised Melee Weapon.
- This ability can allow a strong character to move other creatures and objects to more desirable locations, though it usually involves smashing said creature or object into the ground. Canceling your action allows movement without making the attack, and only uses movement as a result - no actions expended (though you need an action to attempt the Improvised Melee Weapon).
  - This feature can be further used to relocate creatures or objects by use of the fast travel system. While still moving the object/creature that is to be used as a melee weapon, quickly fast travel to your desired location. If you manage to fast travel before completing the attack, you and the held creature will be teleported together. Without a clear path back to their original location, NPCs will remain locked in their new location, allowing players to create a convenient hub of Merchants in one fast travel location.
  - This can be used to make certain fights much easier. For example, Gortash can be brought to a tall ledge and thrown to the ground, instantly killing him.

## Notes and references

1. ↑ 1.0 1.1 1.2 This weight is not influenced by a creatures equipped items or items inside a creatures inventory or a container. The weight is not how much it weighs to pick up or have in your inventory, but the weight of only the object/creature itself. You can see this weight by clicking **"Examine -> Detailed Info"** and looking under **"Weight: "**.
2. ↑ From the definition of `CanImprovisedWeaponWeight()` in `Scripts/thoth/helpers/CommonConditions.khn`.
