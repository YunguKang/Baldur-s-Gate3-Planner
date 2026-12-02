---
id: dirty-trick-flick-o-the-wrist
title_en: 'Dirty Trick: Flick o'' the Wrist'
section: features/actions
source_url: https://bg3.wiki/wiki/Dirty_Trick:_Flick_o'_the_Wrist
source_revision: 447192
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Dexterity saving throws
- Melee weapon attacks
- Bonus actions
- Bugs
- Patch 8 content
uids:
- Target_DirtyTrick_Disarm
properties:
  Cost: Bonus Action
  Damage: Normal weapon damage
  Details:
  - Melee Weapon Attack Roll
  - DEX Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: Creature wielding a weapon'
---

# Dirty Trick: Flick o' the Wrist

**Dirty Trick: Flick o' the Wrist** is a weapon action available only to [Swashbuckler](../../classes/subclasses/swashbuckler.md) rogues.

## Description

Flick your weapon at a target and possibly [Disarm](../../conditions/disarmed.md) them.

Gain [Advantage](../../core-rules/advantage.md) on your next attack.

Must be wielding a [finesse](../../equipment/weapon-properties/finesse.md) weapon in main hand

Target must be wielding a weapon

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)
  - Targets: Creature wielding a weapon

## Technical details

UID

`Target_DirtyTrick_Disarm`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Weapon Dropped!

**[Weapon Dropped!](https://bg3.wiki/wiki/Weapon_Dropped!)**

Duration: 1 turn

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- An enemy has made you drop your weapon to the ground.

## Condition: Dirty Advantage

**[Dirty Advantage](https://bg3.wiki/wiki/Dirty_Advantage)**

Duration: 2 turns

- Gain [Advantage](../../core-rules/advantage.md) on your next attack.

## How to learn

Classes:

- Class level 4: [Swashbuckler](../../classes/subclasses/swashbuckler.md)

## Notes

- This action uses [spell save DC](../../core-rules/dice-rolls.md) calculated using [Charisma](../../core-rules/abilities/charisma.md).
- Dirty Advantage is only granted if the attack hits, but it does not require the target to fail its save against being disarmed.
- This action works with [Great Weapon Master](../../feats/feats.md).

## Bugs

- This action does not trigger [weapon functors](https://bg3.wiki/wiki/List_of_weapons_with_weapon_functors).
