---
id: topple-the-big-folk
title_en: Topple the Big Folk
section: features/actions
source_url: https://bg3.wiki/wiki/Topple_the_Big_Folk
source_revision: 433027
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Weapon actions
- Strength saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Slashing damage
uids:
- Target_MAG_WeaponAction_GiantSubjugation
properties:
  Cost: Action
  'Damage: 2~12 + modifiers': Normal weapon damage + Proficiency bonus Slashing + 2d6 Slashing (Against large or greater creatures)
  Details:
  - Melee Weapon Attack Roll
  - STR Save (Weapon action DC + 2)
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Topple the Big Folk

**Topple the Big Folk** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Balduran's Giantslayer](../../equipment/weapons/baldurans-giantslayer.md).

## Description

Deal additional damage equal to your [proficiency bonus](../../core-rules/proficiency.md). On a hit, Large, Huge, or Gargantuan creatures take an additional 2d6 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage and must succeed a [Strength](../../core-rules/abilities/strength.md) [Saving Throw](../../core-rules/saving-throws.md) or fall [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12 + modifiers**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 2d6 [Slashing](../../core-rules/damage-types/slashing.md) (Against [large](https://bg3.wiki/wiki/Large) or greater creatures)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)
  - Range: Normal weapon range
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_GiantSubjugation`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Granted by items:

- [Balduran's Giantslayer](../../equipment/weapons/baldurans-giantslayer.md)

## Notes

- Perhaps surprisingly, [Steel Watchers](https://bg3.wiki/wiki/Steel_Watcher_(creature)) cannot be knocked Prone as they are immune to [Unconscious](../../conditions/technical/unconscious-status-group.md), of which Prone is categorized under.
