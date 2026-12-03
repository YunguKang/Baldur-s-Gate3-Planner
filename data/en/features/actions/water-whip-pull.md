---
id: water-whip-pull
title_en: 'Water Whip: Pull'
section: features/actions
source_url: https://bg3.wiki/wiki/Water_Whip:_Pull
source_revision: 449402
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
- Actions that push or pull
uids:
- Target_WaterWhip_Pull
properties:
  Cost: Action + 2 Ki Points
  'Damage: 3~30': 3d10 Bludgeoning
  Details:
  - DEX Save (Weapon action DC)
  - 'Range: 9 m (30 ft)'
  - 'Pulls: 9 m (30 ft)'
---

# Water Whip: Pull

**Water Whip: Pull** is a class action that allows a [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) monk to deal damage and pull a target towards them.

## Description

Use the water whip to pull the target towards you.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + 2 [Ki Points](../other/ki-point.md)
- **Damage: 3~30**: 3d10 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))
  - Range: 9 m (30 ft)
  - Pulls: 9 m (30 ft)

## At higher levels

At level 9 with [Improved Elemental Casting](../passive/improved-elemental-casting.md), the damage increases to 4d10 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md).

## Technical details

UID

`Target_WaterWhip_Pull`

Spell flags

DisableBlood, [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Martial Arts: Unarmed Strike

**[Martial Arts: Unarmed Strike](../../conditions/martial-arts-unarmed-strike.md)**

Duration: 1 turn

- You can make an unarmed attack as a [Bonus Action](../../core-rules/resources.md) this turn.

## How to learn

This spell is a variation of:<br>[Water Whip](water-whip.md)

## Notes

- Along with [Fangs of the Fire Snake](fangs-of-the-fire-snake.md) (which uses an unarmed attack roll), this is the only other Way of Four Elements abilities that scales with Strength or Dexterity rather than Wisdom.
- Since this uses weapon action DC, [Heightened Manoeuvre](../passive/heightened-manoeuvre.md) from the [Gauntlets of the Warmaster](../../equipment/handwear/gauntlets-of-the-warmaster.md) will apply. Conversely, bonuses to spell save DC such as [Lay Bare Their Weakness](../passive/lay-bare-their-weakness.md) from the [Hat of Uninhibited Kushigo](../../equipment/headwear/hat-of-uninhibited-kushigo.md) *will not* apply.

## Bugs

- Pulling a target off of a ledge with this spell cannot cause fall damage since it is missing the [AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md) flag.
- The combat log will incorrectly show the DC calculation as the base DC + Wisdom modifier + proficiency bonus, but the resulting DC will still be based on the higher of the character's Dexterity or Strength modifier.
