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

**Dazzling Ray** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Fabricated Arbalest](https://bg3.wiki/wiki/Fabricated_Arbalest).

## Description

Unleash a beam of brilliant light that [Blinds](https://bg3.wiki/wiki/Blinded) all creatures in its path.

Until the spell ends, you can recast the spell. Casting it again may possibly [Burn](https://bg3.wiki/wiki/Burning) you each time you recast it.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~20**: 2d10 [Radiant](https://bg3.wiki/wiki/Radiant)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Targets still take half damage.)
  - AoE: 18 m (60 ft) Line
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - [Concentration](https://bg3.wiki/wiki/Concentration)
  - Must be [proficient](https://bg3.wiki/wiki/Proficient) with weapon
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

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](https://bg3.wiki/wiki/Advantage).

## Condition: Dazzling Ray

**[Dazzling Ray](https://bg3.wiki/wiki/Dazzling_Ray_(condition))**

Duration: 10 turns

- The affected creature can fire a [Dazzling Ray](https://bg3.wiki/wiki/Recast_Dazzling_Ray).

## How to learn

Granted by items:

- [Fabricated Arbalest](https://bg3.wiki/wiki/Fabricated_Arbalest)

## Notes

- Dazzling Ray uses the wielder's [spell save DC](https://bg3.wiki/wiki/Spell_save_DC) rather than their [weapon action DC](https://bg3.wiki/wiki/Weapon_action_DC) and does not involve an attack roll. Consequently, it does not count as an attack for [Extra Attack](https://bg3.wiki/wiki/Extra_Attack).
- Dazzling Ray uses concentration similar to other spells that can be recast like [Sunbeam](https://bg3.wiki/wiki/Sunbeam).
- While concentrating, the wielder gains a separate weapon action called [Recast Dazzling Ray](https://bg3.wiki/wiki/Recast_Dazzling_Ray).
  - Recast Dazzling Ray only becomes available when the initial cast of Dazzling Ray strikes a target.
  - When casting Recast Dazzling Ray, the wielder makes a hidden [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 14 [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to avoid being [Burned](https://bg3.wiki/wiki/Burning) for 2 turns.
  - When the wielder is burned, they immediately take 1d4 [Fire](https://bg3.wiki/wiki/Fire) which may break their concentration on Dazzling Ray.
