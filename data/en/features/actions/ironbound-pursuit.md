---
id: ironbound-pursuit
title_en: Ironbound Pursuit
section: features/actions
source_url: https://bg3.wiki/wiki/Ironbound_Pursuit
source_revision: 318018
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Bludgeoning damage
- Actions that push or pull
uids:
- Target_IronboundPursuit_RedCap
- Target_IronboundPursuit_RedCap_Hardcore
properties:
  Cost: Action
  'Damage: 3~24 + modifiers': 3d8 + Strength modifier Bludgeoning
  Details:
  - DEX Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
  - 'Pushes: 2 m (7 ft)'
---

# Ironbound Pursuit

**Ironbound Pursuit** is a melee class action used by [Redcaps](../../races/redcap.md).

## Description

Launch a flying kick that pushes the target back 2 m (7 ft) and knocks it [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~24 + modifiers**: 3d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)
  - Pushes: 2 m (7 ft)

## Technical details

UIDs

`Target_IronboundPursuit_RedCap`

Normal version which deals 3d8

`Target_IronboundPursuit_RedCap_Hardcore`

Tactician version which deals 3d10

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Redcap](../../races/redcap.md)

## Notes

- On [Tactician](../../core-rules/difficulty.md) difficulty, Ironbound Pursuit deals 3d10 + Strength [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) instead.
