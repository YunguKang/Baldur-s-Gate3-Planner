---
id: flurry-of-blows-topple
title_en: 'Flurry of Blows: Topple'
section: features/actions
source_url: https://bg3.wiki/wiki/Flurry_of_Blows:_Topple
source_revision: 439304
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions which use weapon action DC
- Melee unarmed attacks
- Bonus actions
- Ki actions
- Sources of Bludgeoning damage
uids:
- Target_OpenHandTechnique_Knock
properties:
  Cost: Bonus Action + Ki Point
  Damage: Unarmed Bludgeoning + Unarmed Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - DEX Save (Weapon action DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Flurry of Blows: Topple

**Flurry of Blows: Topple** is a [Way of the Open Hand](../../classes/subclasses/way-of-the-open-hand.md) monk class action. It is an enhanced variant of [Flurry of Blows](flurry-of-blows.md) that can potentially knock a target [Prone](../../conditions/prone.md).

## Description

Punch twice in quick succession and potentially knock the target [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Ki Point](../other/ki-point.md)
- **Damage**: Unarmed [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ Unarmed [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_OpenHandTechnique_Knock`

Spell flags

DisableBlood, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Classes:

- Class level 3: [Way of the Open Hand](../../classes/subclasses/way-of-the-open-hand.md)

## Notes

- The [Saving Throw](../../core-rules/saving-throws.md) for this attack is rolled against the attacker's [Weapon action DC](https://bg3.wiki/wiki/Weapon_action_DC) given by:

- Weapon action DC = 8 + [Proficiency Bonus](../../core-rules/proficiency.md) + [Strength](../../core-rules/abilities/strength.md) or [Dexterity](../../core-rules/abilities/dexterity.md) modifier

- The [Saving Throw](../../core-rules/saving-throws.md) is rolled when the second punch lands. If it misses, the target cannot be knocked [Prone](../../conditions/prone.md) even if the first punch lands.
- This attack is equivalent to two [Unarmed Strikes](unarmed-strike.md) and is affected by [everything that applies to normal unarmed attacks](../../lists/list-of-features-and-items-that-interact-with-unarmed-strikes.md).
- This attack does not trigger [Extra Attack](../passive/extra-attack.md) since it does not use an [Action](../../core-rules/resources.md).
- Additional sources of [Bonus Action](../../core-rules/resources.md) such as [Wholeness of Body](wholeness-of-body.md) or [Fast Hands](../passive/fast-hands.md) may be used to execute this attack multiple times per turn.
