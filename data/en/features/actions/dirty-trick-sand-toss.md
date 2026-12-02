---
id: dirty-trick-sand-toss
title_en: 'Dirty Trick: Sand Toss'
section: features/actions
source_url: https://bg3.wiki/wiki/Dirty_Trick:_Sand_Toss
source_revision: 447191
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Melee weapon attacks
- Bonus actions
- Sources of Bludgeoning damage
- Bugs
- Patch 8 content
uids:
- Target_DirtyTrick_Blind
properties:
  Cost: Bonus Action
  'Damage: 1~6': 1d6 Bludgeoning
  Details:
  - Melee Weapon Attack Roll
  - CON Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Dirty Trick: Sand Toss

**Dirty Trick: Sand Toss** is a class action available to [Swashbuckler](../../classes/subclasses/swashbuckler.md) rogues.

## Description

Toss a handful of sand at your enemy and possibly [Blind](../../conditions/blinded.md) them.

Gain [Advantage](../../core-rules/advantage.md) on your next attack.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 1~6**: 1d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_DirtyTrick_Blind`

Spell flags

DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Blinded

**[Blinded](../../conditions/blinded.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## Condition: Dirty Advantage

**[Dirty Advantage](https://bg3.wiki/wiki/Dirty_Advantage)**

Duration: 2 turns

- Gain [Advantage](../../core-rules/advantage.md) on your next attack.

## How to learn

Classes:

- Class level 4: [Swashbuckler](../../classes/subclasses/swashbuckler.md)

## Notes

- The [spell save DC](../../core-rules/dice-rolls.md) for this action is calculated with [Dexterity](../../core-rules/abilities/dexterity.md). Despite using a physical ability score, it does not use [weapon action DC](https://bg3.wiki/wiki/Weapon_action_DC) so it still benefits from [anything that improves spell save DC](../../lists/list-of-sources-that-affect-spell-save-dc.md).
- Unlike [Dirty Trick: Flick o' the Wrist](dirty-trick-flick-o-the-wrist.md), Sand Toss does not require a [Finesse](../../equipment/weapon-properties/finesse.md) weapon.
  - The attack roll for this action uses the same ability modifier as the main hand weapon, such as dexterity for finesse weapons, strength for unarmed or standard weapons, and charisma for warlock pact weapons.
- Despite not dealing weapon damage, this action does trigger melee on-hit passives, but no [weapon functors](https://bg3.wiki/wiki/List_of_weapons_with_weapon_functors).

## Bugs

- When used with a ranged weapon currently active, the [attack roll](../../core-rules/attacks.md) uses the [strength](../../core-rules/abilities/strength.md) modifier.
- Since this action makes a melee weapon attack roll, it receives -5 penalty from [Great Weapon Master: All In](../passive/great-weapon-master-all-in.md) but its damage does not increase by 10 when wielding [Two-Handed](../../equipment/weapon-properties/two-handed.md) and [Versatile](../../equipment/weapon-properties/versatile.md) (no shield) weapons.
