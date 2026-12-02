---
id: crushing-flight-owlbear-wild-shape
title_en: Crushing Flight (Owlbear Wild Shape)
section: features/actions
source_url: https://bg3.wiki/wiki/Crushing_Flight_(Owlbear_Wild_Shape)
source_revision: 448928
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Bonus actions
- Movement-expending actions
- Sources of Bludgeoning damage
- Bugs
uids:
- Projectile_Jump_Owlbear_Wildshape_Lunge
properties:
  Cost: Bonus Action + 6 m (20 ft) Movement Speed
  'Damage: 2~16': 2d8 Bludgeoning
  Details:
  - 'STR Save (Spell save DC) (On Save: Target takes reduced damage [ See: Bugs ].)'
  - 'Range: 21 m (70 ft)'
  - 'AoE: 3 m (10 ft) Radius'
---

# Crushing Flight (Owlbear Wild Shape)

> This article is about the version of the ability available in Wild Shape: Owlbear form. For the version used by Owlbear NPCs, see [Crushing Flight](https://bg3.wiki/wiki/Crushing_Flight).

**Crushing Flight** is a class action available in [Wild Shape: Owlbear](https://bg3.wiki/wiki/Wild_Shape:_Owlbear) form. Owlbears use this ability to cover large swaths of ground while attacking opponents.

## Description

Leap at a target to bite it and knock it [Prone](https://bg3.wiki/wiki/Prone).

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + 6 m (20 ft) [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed)
- **Damage: 2~16**: 2d8 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Target takes reduced damage*[See: Bugs]*.)
  - Range: 21 m (70 ft)
  - AoE: 3 m (10 ft) Radius

## At higher levels

- At Level 4, this attack deals an additional 1d4 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) damage.
- At Level 8, this additional damage becomes 1d6 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning).
- At Level 12, this additional damage becomes 1d8 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning).

## Technical details

UID

`Projectile_Jump_Owlbear_Wildshape_Lunge`

Spell flags

CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IgnoreVisionBlock](https://bg3.wiki/wiki/IgnoreVisionBlock_(spell_flag)), [IsJump](https://bg3.wiki/wiki/IsJump_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 1 turn

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Armoured Owlbear](https://bg3.wiki/wiki/Armoured_Owlbear) and [Wild Shape: Owlbear](https://bg3.wiki/wiki/Wild_Shape:_Owlbear)

## Notes

- This action has two separate, overlapping components which can inflict [Prone](https://bg3.wiki/wiki/Prone). Each has a separate [Spell Save DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) [Strength](https://bg3.wiki/wiki/Strength) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) so an enemy must succeed at both or get knocked prone.
  - First is the prone effect built innately into the action which inflicts prone for just one turn. It will show in the combat log as "Saving Throw against Crushing Flight."
  - A secondary explosion is created on landing (`Projectile_Jump_Knockdown_AOE`). it will inflict prone for two turns and show in the combat log as "Saving Throw against a blast from..."
- The base range of the jump is 16 m (53 ft). It scales with [Strength](https://bg3.wiki/wiki/Strength) and benefits from the same modifiers as a normal [Jump](https://bg3.wiki/wiki/Jump). With the owlbear's 20 Strength and no other modifiers, the range is 21 m (70 ft).
- The owlbear does not take [fall damage](https://bg3.wiki/wiki/Fall_damage) upon landing.
- Additional damage will be added to the attack depending on the weight of the Owlbear and vertical distance travelled. This uses a similar damage calculation to [Throw](https://bg3.wiki/wiki/Throw). Effects like [Enlarge](https://bg3.wiki/wiki/Enlarge) that increase weight will increase damage, as will falling from greater heights.

## Bugs

- Rather than taking half damage on save (which would be (2d8 + bonus damage)/2 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)), targets instead take (1d8 + bonus damage)/2 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) which is closer to one quarter damage.
  - This damage is always dealt as magical, regardless whether or not the attacker has [Primal Strike](https://bg3.wiki/wiki/Primal_Strike).
