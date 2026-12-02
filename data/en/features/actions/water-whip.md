---
id: water-whip
title_en: Water Whip
section: features/actions
source_url: https://bg3.wiki/wiki/Water_Whip
source_revision: 424786
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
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
- Target_WaterWhip
- Target_WaterWhip_Umberlee
properties:
  Cost: Action + 2 Ki Points
  'Damage: 3~30': 3d10 Bludgeoning
  Details:
  - 'DEX Save (Weapon action DC) (On Save: Target still takes half damage but no other effects)'
  - 'Range: 9 m (30 ft)'
---

# Water Whip

**Water Whip** is an action that allows a [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) monk to either knock a target prone, or pull it closer.

## Description

Possibly pulls a target 9 m (30 ft) toward you or knocks it [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + 2 [Ki Points](../other/ki-point.md)
- **Damage: 3~30**: 3d10 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md)) (On Save: Target still takes half damage but no other effects)
  - Range: 9 m (30 ft)

## At higher levels

At level 9 with [Improved Elemental Casting](../passive/improved-elemental-casting.md), the damage increases to 4d10 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md).

## Technical details

UIDs

`Target_WaterWhip`

The normal version accessible through Way of the Four Elements

`Target_WaterWhip_Umberlee`

Version used by Allandra Grey that does not used Ki points or grant a bonus unarmed strike

Spell flags

DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag))

## Variants

- [Water Whip: Knock Prone](https://bg3.wiki/wiki/Water_Whip:_Knock_Prone)
- [Water Whip: Pull](https://bg3.wiki/wiki/Water_Whip:_Pull)

## Grants:

- [Martial Arts: Bonus Unarmed Strike](../passive/martial-arts-bonus-unarmed-strike.md)

## How to learn

Classes:

- Class level 3: [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md)

## Notes

- Along with [Fangs of the Fire Snake](fangs-of-the-fire-snake.md) (which uses an unarmed attack roll), this is the only other Way of Four Elements abilities that scales with Strength or Dexterity rather than Wisdom.
- Since this uses weapon action DC, [Heightened Manoeuvre](https://bg3.wiki/wiki/Heightened_Manoeuvre) from the [Gauntlets of the Warmaster](https://bg3.wiki/wiki/Gauntlets_of_the_Warmaster) will apply. Conversely, bonuses to spell save DC such as [Lay Bare Their Weakness](../passive/lay-bare-their-weakness.md) from the [Hat of Uninhibited Kushigo](../../equipment/headwear/hat-of-uninhibited-kushigo.md) *will not* apply.

## Bugs

- The combat log will incorrectly show the DC calculation as the base DC + Wisdom modifier + proficiency bonus, but the resulting DC will still be based on the higher of the character's Dexterity or Strength modifier.
