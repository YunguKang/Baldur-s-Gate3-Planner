---
id: improvised-melee-weapon-bonus-action
title_en: Improvised Melee Weapon (Bonus Action)
section: features/actions
source_url: https://bg3.wiki/wiki/Improvised_Melee_Weapon_(Bonus_Action)
source_revision: 448406
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Bonus actions
- Sources of Bludgeoning damage
uids:
- Throw_ImprovisedWeaponBerserker
properties:
  Cost: Bonus Action
  Damage: Object Bludgeoning
  Details:
  - Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Improvised Melee Weapon (Bonus Action)

> See also: [Improvised Melee Weapon](https://bg3.wiki/wiki/Improvised_Melee_Weapon)

**Improvised Melee Weapon** is a [Berserker](https://bg3.wiki/wiki/Berserker) [Barbarian](https://bg3.wiki/wiki/Barbarian) class action that allows the user to improvise an attack by picking up an item or creature off the ground using a bonus action. Can only be used while [Raging](https://bg3.wiki/wiki/Frenzy).

## Description

Pick up an item or creature and use it to make a melee attack.

Your [Strength](https://bg3.wiki/wiki/Strength) affects how much weight you can lift. Heavier items deal more damage.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Damage**: Object [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)

Range for picking up objects from the ground is AoE: 1 m (3 ft) Radius

- Damage:
  - For weapons with the [Thrown](https://bg3.wiki/wiki/Thrown) property, the damage roll and damage type is the same as the weapon's melee damage
  - For other objects and creatures, damage is determined by the targets weight of the object being thrown:
    - Light objects: under Weight: 10 kg (20 lb):<br>1d4 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) damage.
    - Medium objects: Weight: 10 kg (20 lb) - 50 kg / 100 lb:<br>2d4 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) damage.
    - Heavy objects: over Weight: 50 kg (100 lb):<br>2d4 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) damage.
- If the thrown object or creature is heavier than half the target's weight the target is knocked back 2 m (7 ft).
- If the thrown object or creature is heavier than the target's weight the target becomes [Prone](https://bg3.wiki/wiki/Prone) (no saving throw).
- Throwing a creature will apply [Prone](https://bg3.wiki/wiki/Prone) to that thrown creature (no saving throw).

## Technical details

UID

`Throw_ImprovisedWeaponBerserker`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), CombatLogSetSingleLineRoll, [IgnoreSilence](https://bg3.wiki/wiki/IgnoreSilence_(spell_flag)), [IgnoreVisionBlock](https://bg3.wiki/wiki/IgnoreVisionBlock_(spell_flag)), InventorySelection, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), PickupEntityAndMove, [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag)), [Temporary](https://bg3.wiki/wiki/Temporary_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 1 turn

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Classes:

- Class level 3: [Berserker](https://bg3.wiki/wiki/Berserker)

## Notes

- A creature can pick up items and other creatures weighing up to 0.2⋅Strength2 kg (derived from the definition of `CanImprovisedWeaponWeight()` in `Scripts/thoth/helpers/CommonConditions.khn`). For example, with a [Strength](https://bg3.wiki/wiki/Strength) score of 18, the weight limit for Improvised Weapon is Weight: 64.8 kg (129.6 lb).
  - It requires a Strength of at least 20 to pick up a normal humanoid (Weight: 75 kg (150 lb)).
- **Improvised Melee Weapon** counts as a melee unarmed attack.
  - The [Tavern Brawler](https://bg3.wiki/wiki/Tavern_Brawler) feat improves Improvised Melee Weapon.
- The target's weight is not influenced by a creatures equipped items or items inside a creatures inventory or a container. The weight is not how much it weighs to pick up or have in your inventory, but the weight of only the object/creature itself. The target's weight can be seen by clicking **"Examine -> Detailed Info"** and looking under **"Weight: "**.
