---
id: backbreaker
title_en: Backbreaker
section: features/actions
source_url: https://bg3.wiki/wiki/Backbreaker
source_revision: 373567
source_lastmod: '2026-11-28T13:23:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Strength saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Bludgeoning damage
- Bugs
uids:
- Target_PostureBreaker
properties:
  Cost: Action
  'Damage: 1~4 + modifiers': 1d4 + Strength or Dexterity modifier Bludgeoning
  Details:
  - Melee Weapon Attack Roll
  - 'STR Save (Weapon action DC) (On Save: Targets aren''t knocked prone.)'
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
---

# Backbreaker

**Backbreaker** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to characters [proficient](../../core-rules/proficiency.md) in and wielding a [maul](../../equipment/other/mauls.md) or [warhammer](../../equipment/other/warhammers.md) in their main hand.

## Description

Put extra force behind your strike to possibly knock your enemy [Prone](../../conditions/prone.md).

The target can't be Huge in size.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~4 + modifiers**: 1d4 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md)) (On Save: Targets aren't knocked prone.)
  - Range: Normal weapon range
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Target_PostureBreaker`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Granted by wielding the following weapon types with [proficiency](../../core-rules/proficiency.md):

- [Mauls](../../equipment/other/mauls.md)
- [Warhammers](../../equipment/other/warhammers.md)

## Bugs

- This attack may only target characters that are [Large](https://bg3.wiki/wiki/Large) size or smaller, and is missing the related tooltip warning found on similar attacks, such as [Trip Attack (Melee)](https://bg3.wiki/wiki/Trip_Attack_(Melee)).
