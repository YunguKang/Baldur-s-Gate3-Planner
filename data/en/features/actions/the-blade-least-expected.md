---
id: the-blade-least-expected
title_en: The Blade Least Expected
section: features/actions
source_url: https://bg3.wiki/wiki/The_Blade_Least_Expected
source_revision: 448973
source_lastmod: '2026-11-28T13:28:21Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Ranged unarmed attacks
- Actions
- Sources of Piercing damage
uids:
- Throw_LOW_NineFingers_SneakyDagger
- Throw_LOW_NineFingers_SneakyDagger_2
- Throw_LOW_NineFingers_SneakyDagger_3
properties:
  Cost: Action
  'Damage: 15~48 + modifiers': 1d4 + 8 + Dexterity modifier Piercing + 6d6 Piercing
  Details:
  - Ranged Unarmed Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Three times per turn'
---

# The Blade Least Expected

**The Blade Least Expected** is an [action](../../core-rules/resources.md) used by [Nine-Fingers Keene](../../creatures/nine-fingers-keene.md) that allows her to throw various daggers at an enemy.

## Description

Hit a foe against whom you've got [Advantage](../../core-rules/advantage.md)*[See Notes]*, dealing [Sneak Attack (Melee)](sneak-attack-melee.md) damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 15~48 + modifiers**: 1d4 + 8 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Piercing](../../core-rules/damage-types/piercing.md)+ 6d6 [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Ranged Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Recharge: Three times per turn

## Technical details

UIDs

`Throw_LOW_NineFingers_SneakyDagger`

`Throw_LOW_NineFingers_SneakyDagger_2`

`Throw_LOW_NineFingers_SneakyDagger_3`

Spell flags

AbortOnSecondarySpellRollFail, [AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), CombatLogSetSingleLineRoll, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), InventorySelection, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

Used by creatures: [Nine-Fingers Keene](../../creatures/nine-fingers-keene.md)

## Notes

- The requirements for getting the extra damage are the same as [Sneak Attack (Melee)](sneak-attack-melee.md), and does not necessarily require [Advantage](../../core-rules/advantage.md) if an ally is adjacent to the target.
- This ability actually has a once-per-turn restriction, but Nine-Fingers Keene has 3 identical versions of the ability so she can effectively use it 3 times per turn thanks to her [Dagger Specialist](../passive/dagger-specialist.md) feature.
- Keene also has [Dagger Thrower](../passive/dagger-thrower.md) which adds 8 damage to each throw.
