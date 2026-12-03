---
id: throat-punch
title_en: Throat Punch
section: features/actions
source_url: https://bg3.wiki/wiki/Throat_Punch
source_revision: 377305
source_lastmod: '2026-11-28T13:28:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions which use weapon action DC
- Melee unarmed attacks
- Actions
- Ki actions
- Sources of Bludgeoning damage
- Bugs
uids:
- Target_LOW_BhaalCultist_ThroatPunch
properties:
  Cost: Action
  Cost on hit: Ki Point
  'Damage: 1~6 + modifiers': 1d6 + Strength or Dexterity modifier Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - CON Save (Weapon action DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Throat Punch

**Throat Punch** is a unique weapon action used by [Strangler Luke](../../creatures/luke.md). It allows him to possibly [Daze](../../conditions/dazed.md), [Silence](../../conditions/silenced.md), and knock an enemy [Prone](../../conditions/prone.md).

## Description

Throw a ki-empowered punch to a foe's throat, wounding and possibly [Dazing](../../conditions/dazed.md) them, knocking them [Prone](../../conditions/prone.md), and [Silencing](../../conditions/silenced.md) them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Ki Point](../other/ki-point.md)
- **Damage: 1~6 + modifiers**: 1d6 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_LOW_BhaalCultist_ThroatPunch`

Spell flags

DisableBlood, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Dazed

**[Dazed](../../conditions/dazed.md)**

Duration: 1 turn

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throws](../../core-rules/saving-throws.md), can't take [Reactions](../../core-rules/resources.md), and loses the [Dexterity](../../core-rules/abilities/dexterity.md) bonus to their [Armour Class](../../core-rules/armour-class.md).
- Removed if an ally [Helps](help.md) this creature.

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## Condition: Silenced

**[Silenced](../../conditions/silenced.md)**

Duration: 1 turn

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))

- Creature can't speak or cast spells with a verbal component, and is immune to [Thunder](../../core-rules/damage-types/thunder.md) damage.

## How to learn

Used by creatures: [Strangler Luke](https://bg3.wiki/wiki/Strangler_Luke)

## Notes

- This attack forces the enemy to make a single Constitution saving throw. Failing it cause all 3 conditions to be applied.

## Bugs

- The combat log tooltip for this attack incorrectly states it applies [Disarmed](../../conditions/disarmed.md) instead of [Silenced](../../conditions/silenced.md).
