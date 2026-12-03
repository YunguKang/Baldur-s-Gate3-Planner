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

> This article is about the version of the ability available in Wild Shape: Owlbear form. For the version used by Owlbear NPCs, see [Crushing Flight](crushing-flight.md).

**Crushing Flight** is a class action available in [Wild Shape: Owlbear](wild-shape-owlbear.md) form. Owlbears use this ability to cover large swaths of ground while attacking opponents.

## Description

Leap at a target to bite it and knock it [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + 6 m (20 ft) [Movement Speed](../../core-rules/resources.md)
- **Damage: 2~16**: 2d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Target takes reduced damage*[See: Bugs]*.)
  - Range: 21 m (70 ft)
  - AoE: 3 m (10 ft) Radius

## At higher levels

- At Level 4, this attack deals an additional 1d4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage.
- At Level 8, this additional damage becomes 1d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md).
- At Level 12, this additional damage becomes 1d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md).

## Technical details

UID

`Projectile_Jump_Owlbear_Wildshape_Lunge`

Spell flags

CannotTargetItems, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Armoured Owlbear](../../creatures/armoured-owlbear.md) and [Wild Shape: Owlbear](wild-shape-owlbear.md)

## Notes

- This action has two separate, overlapping components which can inflict [Prone](../../conditions/prone.md). Each has a separate [Spell Save DC](../../core-rules/dice-rolls.md) [Strength](../../core-rules/abilities/strength.md) [Saving Throw](../../core-rules/saving-throws.md) so an enemy must succeed at both or get knocked prone.
  - First is the prone effect built innately into the action which inflicts prone for just one turn. It will show in the combat log as "Saving Throw against Crushing Flight."
  - A secondary explosion is created on landing (`Projectile_Jump_Knockdown_AOE`). it will inflict prone for two turns and show in the combat log as "Saving Throw against a blast from..."
- The base range of the jump is 16 m (53 ft). It scales with [Strength](../../core-rules/abilities/strength.md) and benefits from the same modifiers as a normal [Jump](jump.md). With the owlbear's 20 Strength and no other modifiers, the range is 21 m (70 ft).
- The owlbear does not take [fall damage](https://bg3.wiki/wiki/Fall_damage) upon landing.
- Additional damage will be added to the attack depending on the weight of the Owlbear and vertical distance travelled. This uses a similar damage calculation to [Throw](throw.md). Effects like [Enlarge](../../spells/level-2/enlarge.md) that increase weight will increase damage, as will falling from greater heights.

## Bugs

- Rather than taking half damage on save (which would be (2d8 + bonus damage)/2 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)), targets instead take (1d8 + bonus damage)/2 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) which is closer to one quarter damage.
  - This damage is always dealt as magical, regardless whether or not the attacker has [Primal Strike](../passive/primal-strike.md).
