---
id: water-whip-knock-prone
title_en: 'Water Whip: Knock Prone'
section: features/actions
source_url: https://bg3.wiki/wiki/Water_Whip:_Knock_Prone
source_revision: 449401
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions which use weapon action DC
- Actions
- Ki actions
- Sources of Bludgeoning damage
- Bugs
uids:
- Target_WaterWhip_Prone
properties:
  Cost: Action + 2 Ki Points
  'Damage: 3~30': 3d10 Bludgeoning
  Details:
  - DEX Save (Weapon action DC)
  - 'Range: 9 m (30 ft)'
---

# Water Whip: Knock Prone

**Water Whip: Knock Prone** is a class action that allows a [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) monk to deal damage and knock a target prone.

## Description

Use the water whip to knock the target [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + 2 [Ki Points](../other/ki-point.md)
- **Damage: 3~30**: 3d10 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))
  - Range: 9 m (30 ft)

## At higher levels

At level 9 with [Improved Elemental Casting](../passive/improved-elemental-casting.md), the damage increases to 4d10 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md).

## Technical details

UID

`Target_WaterWhip_Prone`

Spell flags

DisableBlood, [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: Until [long rest](../../core-rules/resting.md)

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## Condition: Martial Arts: Unarmed Strike

**[Martial Arts: Unarmed Strike](../../conditions/martial-arts-unarmed-strike.md)**

Duration: 1 turn

- You can make an unarmed attack as a [Bonus Action](../../core-rules/resources.md) this turn.

## How to learn

This spell is a variation of:<br>[Water Whip](water-whip.md)

## Notes

- This spell and [Trip Attack (Ranged)](trip-attack-ranged.md) are the only two sources of an indefinite prone effect. While an enemy can spend movement speed to end the [Prone](../../conditions/prone.md) condition and get up, if it is prevented from moving (e.g. with [Ensnared](../../conditions/ensnared.md), [Enwebbed](../../conditions/enwebbed.md), or [Frightened](../../conditions/frightened.md)), it will remain prone indefinitely.
- Along with [Fangs of the Fire Snake](fangs-of-the-fire-snake.md) (which uses an unarmed attack roll), this is the only other Way of Four Elements abilities that scales with Strength or Dexterity rather than Wisdom.
- Since this uses weapon action DC, [Heightened Manoeuvre](../passive/heightened-manoeuvre.md) from the [Gauntlets of the Warmaster](../../equipment/handwear/gauntlets-of-the-warmaster.md) will apply. Conversely, bonuses to spell save DC such as [Lay Bare Their Weakness](../passive/lay-bare-their-weakness.md) from the [Hat of Uninhibited Kushigo](../../equipment/headwear/hat-of-uninhibited-kushigo.md) *will not* apply.

## Bugs

- The combat log will incorrectly show the DC calculation as the base DC + Wisdom modifier + proficiency bonus, but the resulting DC will still be based on the higher of the character's Dexterity or Strength modifier.
