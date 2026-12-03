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

> See also: [Improvised Melee Weapon](improvised-melee-weapon.md)

**Improvised Melee Weapon** is a [Berserker](../../classes/subclasses/berserker.md) [Barbarian](../../classes/barbarian.md) class action that allows the user to improvise an attack by picking up an item or creature off the ground using a bonus action. Can only be used while [Raging](frenzy.md).

## Description

Pick up an item or creature and use it to make a melee attack.

Your [Strength](../../core-rules/abilities/strength.md) affects how much weight you can lift. Heavier items deal more damage.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage**: Object [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

Range for picking up objects from the ground is AoE: 1 m (3 ft) Radius

- Damage:
  - For weapons with the [Thrown](../../equipment/weapon-properties/thrown.md) property, the damage roll and damage type is the same as the weapon's melee damage
  - For other objects and creatures, damage is determined by the targets weight of the object being thrown:
    - Light objects: under Weight: 10 kg (20 lb):<br>1d4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage.
    - Medium objects: Weight: 10 kg (20 lb) - 50 kg / 100 lb:<br>2d4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage.
    - Heavy objects: over Weight: 50 kg (100 lb):<br>2d4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage.
- If the thrown object or creature is heavier than half the target's weight the target is knocked back 2 m (7 ft).
- If the thrown object or creature is heavier than the target's weight the target becomes [Prone](../../conditions/prone.md) (no saving throw).
- Throwing a creature will apply [Prone](../../conditions/prone.md) to that thrown creature (no saving throw).

## Technical details

UID

`Throw_ImprovisedWeaponBerserker`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), CombatLogSetSingleLineRoll, [IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), InventorySelection, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), PickupEntityAndMove, [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md), [Temporary](../../spells/technical/temporary-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Classes:

- Class level 3: [Berserker](../../classes/subclasses/berserker.md)

## Notes

- A creature can pick up items and other creatures weighing up to 0.2⋅Strength2 kg (derived from the definition of `CanImprovisedWeaponWeight()` in `Scripts/thoth/helpers/CommonConditions.khn`). For example, with a [Strength](../../core-rules/abilities/strength.md) score of 18, the weight limit for Improvised Weapon is Weight: 64.8 kg (129.6 lb).
  - It requires a Strength of at least 20 to pick up a normal humanoid (Weight: 75 kg (150 lb)).
- **Improvised Melee Weapon** counts as a melee unarmed attack.
  - The [Tavern Brawler](../passive/tavern-brawler.md) feat improves Improvised Melee Weapon.
- The target's weight is not influenced by a creatures equipped items or items inside a creatures inventory or a container. The weight is not how much it weighs to pick up or have in your inventory, but the weight of only the object/creature itself. The target's weight can be seen by clicking **"Examine -> Detailed Info"** and looking under **"Weight: "**.
