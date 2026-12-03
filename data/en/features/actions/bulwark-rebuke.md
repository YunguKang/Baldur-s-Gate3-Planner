---
id: bulwark-rebuke
title_en: Bulwark Rebuke
section: features/actions
source_url: https://bg3.wiki/wiki/Bulwark_Rebuke
source_revision: 388810
source_lastmod: '2026-11-28T13:27:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Reactions
- Sources of Force damage
uids:
- Target_Legendary_ShieldBlow_Riposte
properties:
  Cost: Reaction
  'Damage: 2~8': 2d4 Force
  Details:
  - 'STR Save (Spell save DC) (On Save: Target still takes 1d4 Force damage but is not knocked Prone.)'
  - 'Melee: 1.5 m (5 ft)'
---

# Bulwark Rebuke

**Bulwark Rebuke** is a reaction gained from the [Rebuke of the Mighty](../passive/rebuke-of-the-mighty.md) passive feature that allows you to strike back at an enemy that hits you, dealing damage and knocking them [Prone](../../conditions/prone.md).

## Description

When a foe hits you with a melee attack, deal it 2d4 [Force](../../core-rules/damage-types/force.md) and possibly knock it [Prone](../../conditions/prone.md).

The creature takes half damage on a successful [Saving Throw](../../core-rules/saving-throws.md).

## Properties

- **Cost**: [Reaction](../../core-rules/resources.md)
- **Damage: 2~8**: 2d4 [Force](../../core-rules/damage-types/force.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Target still takes 1d4 [Force](../../core-rules/damage-types/force.md) damage but is not knocked [Prone](../../conditions/prone.md).)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Legendary_ShieldBlow_Riposte`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Granted by items:

- [Viconia's Walking Fortress](../../equipment/shields/viconias-walking-fortress.md)

## Notes

- As the saving throw to apply prone checks the wielder's spell save DC, Bulwark Rebuke is more effective on casters than it is on martial characters.
