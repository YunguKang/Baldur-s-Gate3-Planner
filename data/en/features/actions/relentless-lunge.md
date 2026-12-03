---
id: relentless-lunge
title_en: Relentless Lunge
section: features/actions
source_url: https://bg3.wiki/wiki/Relentless_Lunge
source_revision: 316619
source_lastmod: '2026-11-28T13:27:35Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Bonus actions
- Movement-expending actions
- Sources of Bludgeoning damage
- Bugs
- Slayer actions
uids:
- Projectile_TerrifyingLunge_Slayer
- Projectile_TerrifyingLunge_Slayer_10
properties:
  Cost: Bonus Action + 3 m (10 ft) Movement Speed
  'Damage: 2~12 + modifiers': 2d6 + Strength modifier Bludgeoning
  Details:
  - STR Save (Spell save DC)
  - 'Range: Jump range'
  - 'AoE: 5 m (17 ft) Radius'
  - 'Recharge: Per turn'
---

# Relentless Lunge

**Relentless Lunge** is a special class action available only to the [Slayer](../../creatures/slayer.md). It allows the Slayer to leap through the air, crushing its foes where it lands.

## Description

Leap sinuously and smash into your foes, possibly knocking them [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + 3 m (10 ft) [Movement Speed](../../core-rules/resources.md)
- **Damage: 2~12 + modifiers**: 2d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: [Jump](jump.md) range
  - AoE: 5 m (17 ft) Radius
  - Recharge: Per turn

## At higher levels

At level 10, the damage becomes 4d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)

## Technical details

UIDs

`Projectile_TerrifyingLunge_Slayer`

Base version which deals 2d6 damage

`Projectile_TerrifyingLunge_Slayer_10`

Level 10 upgrade which deals 4d6 damage

Spell flags

[IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Slayer](../../creatures/slayer.md)

## Notes

- The range is equal to the normal [Jump](jump.md) and all modifiers that apply to jump range apply to the range of this attack as well. Before level 10, the range is 9.5 m (32 ft) (due to the Slayer's Strength modifier of +5). After level 10, the range increases to 11.5 m (38 ft) (due to the Slayer's Strength modifier of +7).
- As of Patch 6, this attack can now break [Sanctuary](../../conditions/sanctuary-condition.md).

## Bugs

- The [spell save DC](../../core-rules/dice-rolls.md) of the Slayer's actions uses the [spellcasting ability](../../spells/spells.md) of the last class you took a *first* level in, but with the Slayer's ability scores. This results in a very low DC due to the Slayer's low mental ability scores. In particular, Fighters, Rogues, Wizards, Clerics, Druids, Monks, and Rangers have a +0 spellcasting modifier from Intelligence or Wisdom in Slayer form, while Barbarians, Bards, Paladins, Sorcerers, and Warlocks have a -1 spellcasting modifier from Charisma while in Slayer form.

- `AreaRadius` is incorrectly set at 18 m (60 ft), causing the appearance that the area of effect radius is much larger than it actually is.
