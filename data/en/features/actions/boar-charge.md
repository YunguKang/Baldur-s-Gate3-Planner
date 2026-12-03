---
id: boar-charge
title_en: Boar Charge
section: features/actions
source_url: https://bg3.wiki/wiki/Boar_Charge
source_revision: 393542
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Melee unarmed attacks
- Actions
- Sources of Slashing damage
- Rush actions
uids:
- Rush_Rush_Boar_Summon
properties:
  Cost: Action
  'Damage: 2~5': 1d4 + 1 Slashing
  Details:
  - Melee Unarmed Attack Roll
  - STR Save (Spell save DC)
  - 'AoE: 9 m (30 ft) Line'
  - 'Targets: All enemies in path'
  - 'Duration: 2 turns'
---

# Boar Charge

**Boar Charge** is a [Boar Companion](boar-companion.md) action. Boars use this ability to charge toward enemies and deal slashing damage as well as knock them [Prone](../../conditions/prone.md).

## Description

Charge forward, attacking all enemies in the way and possibly knocking them [Prone](../../conditions/prone.md).

Doesn't provoke [Opportunity Attacks](../passive/opportunity-attack.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~5**: 1d4 + 1 [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - AoE: 9 m (30 ft) Line
  - Targets: All enemies in path
  - Duration: 2 turns

## Technical details

UID

`Rush_Rush_Boar_Summon`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md)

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

Used by creatures: [Verres](../../creatures/verres.md), [Verres Calamitosus](../../creatures/verres-calamitosus.md), and [Verres Major](../../creatures/verres-major.md)

## Notes

- At level 5 with [Companion's Bond](../passive/companions-bond.md) and [Rage](rage-boar.md) active, this attack is significantly more powerful than the tooltip suggests. It will deal **Damage: 8~14**1d4 + 1 [Slashing](../../core-rules/damage-types/slashing.md) (Base)+ 1d4 + 2 [Slashing](../../core-rules/damage-types/slashing.md) (From Rage)+ 3 [Slashing](../../core-rules/damage-types/slashing.md) (From Companion's Bond) to *all* enemies in the path of the charge.
- The spellcasting ability used by boar companions is [Strength](../../core-rules/abilities/strength.md). This gives a [Difficulty Class](../../core-rules/dice-rolls.md) for the [Prone](../../conditions/prone.md) effect of 9 at level 3, 13 at level 5, and 14 at level 11. The extremely low DC at level 3 is because the [proficiency bonus](../../core-rules/proficiency.md) of the beast companions is 0 until level 5 when it increases to 3.
- Both [Elixir of Hill Giant Strength](../../items/consumables/elixir-of-hill-giant-strength.md) and [Elixir of Battlemage's Power](../../items/consumables/elixir-of-battlemages-power.md) will increase this DC. Animal companions and other summons can consume these items from the party's inventory.
