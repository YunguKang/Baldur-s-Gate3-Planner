---
id: flurry-of-blows-push
title_en: 'Flurry of Blows: Push'
section: features/actions
source_url: https://bg3.wiki/wiki/Flurry_of_Blows:_Push
source_revision: 418631
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Actions which use weapon action DC
- Melee unarmed attacks
- Bonus actions
- Ki actions
- Sources of Bludgeoning damage
- Actions that push or pull
uids:
- Target_OpenHandTechnique_Push
properties:
  Cost: Bonus Action + Ki Point
  Damage: Unarmed Bludgeoning + Unarmed Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - 'STR Save (Weapon action DC) (On Save: Target is not pushed back.)'
  - 'Melee: 1.5 m (5 ft)'
  - 'Pushes: 5 m (17 ft)'
---

# Flurry of Blows: Push

**Flurry of Blows: Push** is a [Way of the Open Hand](../../classes/subclasses/way-of-the-open-hand.md) monk class action. It is an enhanced variant of [Flurry of Blows](flurry-of-blows.md) that can potentially push the target away.

## Description

Punch twice in quick succession and potentially push your target 5 m (17 ft) away.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Ki Point](../other/ki-point.md)
- **Damage**: Unarmed [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ Unarmed [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md)) (On Save: Target is not pushed back.)
  - Melee: 1.5 m (5 ft)
  - Pushes: 5 m (17 ft)

## Technical details

UID

`Target_OpenHandTechnique_Push`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), DisableBlood, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Classes:

- Class level 3: [Way of the Open Hand](../../classes/subclasses/way-of-the-open-hand.md)

## Notes

- The [Saving Throw](../../core-rules/saving-throws.md) for this attack is rolled against the attacker's [Weapon action DC](https://bg3.wiki/wiki/Weapon_action_DC) given by:

- Weapon action DC = 8 + [Proficiency Bonus](../../core-rules/proficiency.md) + [Strength](../../core-rules/abilities/strength.md) or [Dexterity](../../core-rules/abilities/dexterity.md) modifier

- The [Saving Throw](../../core-rules/saving-throws.md) is rolled when the second punch lands. If it misses, the target cannot be pushed back even if the first punch lands.
- This attack is equivalent to two [Unarmed Strikes](unarmed-strike.md) and is affected by everything that applies to normal unarmed attacks such as [Martial Arts: Deft Strikes](../passive/martial-arts-deft-strikes.md), [Martial Arts: Dextrous Attacks](../passive/martial-arts-dextrous-attacks.md), and [Manifestation of Body](../passive/manifestation-of-body.md).
- This attack does not trigger [Extra Attack](../passive/extra-attack.md) since it does not use an [Action](../../core-rules/resources.md).
- Additional sources of [Bonus Action](../../core-rules/resources.md) such as [Wholeness of Body](wholeness-of-body.md) or [Fast Hands](../passive/fast-hands.md) may be used to execute this attack multiple times per turn.
