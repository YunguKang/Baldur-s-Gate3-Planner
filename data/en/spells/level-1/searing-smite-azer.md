---
id: searing-smite-azer
title_en: Searing Smite (Azer)
section: spells/level-1
source_url: https://bg3.wiki/wiki/Searing_Smite_(Azer)
source_revision: 422944
source_lastmod: '2026-11-28T13:28:23Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Evocation spells
- Constitution saving throws
- Actions
- Sources of Fire damage
uids:
- Target_Smite_Searing_Azer
properties:
  Cost: Action
  'Damage: 2~12': Normal weapon damage + 1d6 Fire + 1d6 Fire (Per turn)
  Details:
  - Attack Roll
  - CON Save
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Once per battle'
  - Concentration
---

# Searing Smite (Azer)

> For the normal version of this spell, see [Searing Smite](searing-smite.md).

**Searing Smite** is a [level 1 evocation spell](../spells.md). It is a unique version of [Searing Smite](searing-smite.md) available to [azers](../../races/azer.md). Compared with the normal version, it does not consume a [Bonus Action](../../core-rules/resources.md) on hit, has a once-per-combat restriction, does not cost spell slots, and of course cannot be [upcasted](../../core-rules/upcasting.md) for extra damage. It cannot be learned by party members.

## Description

Your weapon flares with white-hot intensity. It deals, on top of weapon damage, an extra 1d6 [Fire](../../core-rules/damage-types/fire.md) damage and marks the target with [Searing Smite](../../conditions/searing-smite-condition.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12**: Normal weapon damage+ 1d6 [Fire](../../core-rules/damage-types/fire.md)+ 1d6 [Fire](../../core-rules/damage-types/fire.md) (Per turn)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md)
  - Melee: 1.5 m (5 ft)
  - Recharge: Once per battle
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Smite_Searing_Azer`

Spell flags

[HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), NoCooldownOnMiss

## Condition: Searing Smite

**[Searing Smite](../../conditions/searing-smite-condition.md)**

Duration: 10 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Takes 1d6 [Fire](../../core-rules/damage-types/fire.md) damage per turn.
- The condition ends if target succeeds a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md).

## How to learn

Used by creatures: [Azer](../../races/azer.md)

## Notes

- Missing with this attack does not put it on cooldown.
