---
id: searing-smite
title_en: Searing Smite
section: spells/level-1
source_url: https://bg3.wiki/wiki/Searing_Smite
source_revision: 405755
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Actions
- Bonus actions
- Sources of Fire damage
uids:
- Target_Smite_Searing
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 1 Spell Slot
  'Damage: 2~12': Normal weapon damage + 1d6 Fire + 1d6 Fire (Per turn)
  Details:
  - Attack Roll
  - 'Range: Normal weapon range'
  - Concentration
---

# Searing Smite

**Searing Smite** is a [level 1 evocation spell](../spells.md). It causes the spellcaster's melee weapon to flare with white-hot intensity, searing their targets on hit.

## Description

Your weapon flares with white-hot intensity. It deals, on top of weapon damage, an extra 1d6 [Fire](../../core-rules/damage-types/fire.md) damage and marks the target with [Searing Smite](../../conditions/searing-smite-condition.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Bonus Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 2~12**: Normal weapon damage+ 1d6 [Fire](../../core-rules/damage-types/fire.md)+ 1d6 [Fire](../../core-rules/damage-types/fire.md) (Per turn)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Casting this spell at a higher level deals an extra 1d6 [Fire](../../core-rules/damage-types/fire.md) initial damage for each spell slot level above 1st.

## Technical details

UID

`Target_Smite_Searing`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Searing Smite

**[Searing Smite](../../conditions/searing-smite-condition.md)**

Duration: 10 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Takes 1d6 [Fire](../../core-rules/damage-types/fire.md) damage per turn.
- The condition ends if target succeeds a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md).

## How to learn

Classes:

- Class level 2: [Paladin](../../classes/paladin.md)

Races:

- Character level 3: [Zariel Tiefling](../../races/tiefling.md)

(*Character level* is the sum of all class levels for a multi-classed character.)

Granted by items:

- [Skybreaker](../../equipment/weapons/skybreaker.md) (Recharge: [Long rest](../../core-rules/resting.md))

## Notes

- [Zariel tieflings](../../races/tiefling.md) receive a unique variant, [Legacy of Avernus: Searing Smite](https://bg3.wiki/wiki/Legacy_of_Avernus:_Searing_Smite), which they can cast once per [Long Rest](../../core-rules/resting.md) and does not cost a spell slot.
- See [Smite](../other/smite.md) for additional functionality information.
- The incantation for Searing Smite is **Ardē**, the Latin command *"Burn/blaze!"*
