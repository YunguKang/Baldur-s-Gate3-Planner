---
id: dazzling-ray
title_en: Dazzling Ray
section: features/actions
source_url: https://bg3.wiki/wiki/Dazzling_Ray
source_revision: 446300
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Dexterity saving throws
- Actions
- Sources of Radiant damage
uids:
- Zone_MAG_Automaton_SunbeamShot
properties:
  Cost: Action
  'Damage: 2~20': 2d10 Radiant
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'AoE: 18 m (60 ft) Line'
  - 'Recharge: Short rest'
  - Concentration
  - Must be proficient with weapon
  - 'Duration: 10 turns'
---

# Dazzling Ray

**Dazzling Ray** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Fabricated Arbalest](../../equipment/weapons/fabricated-arbalest.md).

## Description

Unleash a beam of brilliant light that [Blinds](../../conditions/blinded.md) all creatures in its path.

Until the spell ends, you can recast the spell. Casting it again may possibly [Burn](../../conditions/burning.md) you each time you recast it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~20**: 2d10 [Radiant](../../core-rules/damage-types/radiant.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - AoE: 18 m (60 ft) Line
  - Recharge: [Short rest](../../core-rules/resting.md)
  - [Concentration](../../core-rules/concentration.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon
  - Duration: 10 turns

## Technical details

UID

`Zone_MAG_Automaton_SunbeamShot`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Grants:

- [Recast Dazzling Ray](https://bg3.wiki/wiki/Recast_Dazzling_Ray)

## Condition: Blinded (Sunbeam)

**[Blinded](https://bg3.wiki/wiki/Blinded_(Sunbeam))**

Duration: 1 turn

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## Condition: Dazzling Ray

**[Dazzling Ray](https://bg3.wiki/wiki/Dazzling_Ray_(condition))**

Duration: 10 turns

- The affected creature can fire a [Dazzling Ray](https://bg3.wiki/wiki/Recast_Dazzling_Ray).

## How to learn

Granted by items:

- [Fabricated Arbalest](../../equipment/weapons/fabricated-arbalest.md)

## Notes

- Dazzling Ray uses the wielder's [spell save DC](../../core-rules/dice-rolls.md) rather than their [weapon action DC](https://bg3.wiki/wiki/Weapon_action_DC) and does not involve an attack roll. Consequently, it does not count as an attack for [Extra Attack](../passive/extra-attack.md).
- Dazzling Ray uses concentration similar to other spells that can be recast like [Sunbeam](../../spells/level-6/sunbeam.md).
- While concentrating, the wielder gains a separate weapon action called [Recast Dazzling Ray](https://bg3.wiki/wiki/Recast_Dazzling_Ray).
  - Recast Dazzling Ray only becomes available when the initial cast of Dazzling Ray strikes a target.
  - When casting Recast Dazzling Ray, the wielder makes a hidden [DC](../../core-rules/dice-rolls.md) 14 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) to avoid being [Burned](../../conditions/burning.md) for 2 turns.
  - When the wielder is burned, they immediately take 1d4 [Fire](../../core-rules/damage-types/fire.md) which may break their concentration on Dazzling Ray.
