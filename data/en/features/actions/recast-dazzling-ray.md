---
id: recast-dazzling-ray
title_en: Recast Dazzling Ray
section: features/actions
source_url: https://bg3.wiki/wiki/Recast_Dazzling_Ray
source_revision: 448667
source_lastmod: '2026-11-28T13:28:03Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Dexterity saving throws
- Actions
- Sources of Radiant damage
- Bugs
uids:
- Zone_MAG_Automaton_SunbeamShot_Recreate
properties:
  Cost: Action
  'Damage: 2~20': 2d10 Radiant
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'AoE: 18 m (60 ft) Line'
  - Must be proficient with weapon
---

# Recast Dazzling Ray

**Recast Dazzling Ray** is a weapon action granted by [Fabricated Arbalest](https://bg3.wiki/wiki/Fabricated_Arbalest) after using the initial [Dazzling Ray](https://bg3.wiki/wiki/Dazzling_Ray) action. It is equivalent to the initial attack, but has a chance to burn the caster on each recast.

## Description

Unleash a beam of brilliant light that [Blinds](https://bg3.wiki/wiki/Blinded) all creatures in its path.

Recasting this spell may [Burn](https://bg3.wiki/wiki/Burning) you.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~20**: 2d10 [Radiant](https://bg3.wiki/wiki/Radiant)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Targets still take half damage.)
  - AoE: 18 m (60 ft) Line
  - Must be [proficient](https://bg3.wiki/wiki/Proficient) with weapon

## Technical details

UID

`Zone_MAG_Automaton_SunbeamShot_Recreate`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Blinded (Sunbeam)

**[Blinded](https://bg3.wiki/wiki/Blinded_(Sunbeam))**

Duration: 1 turn

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](https://bg3.wiki/wiki/Advantage).

## Condition: Burning

**[Burning](https://bg3.wiki/wiki/Burning)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 14)

- Takes 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage per turn.

## How to learn

Granted by spells:

- [Dazzling Ray](https://bg3.wiki/wiki/Dazzling_Ray)

## Notes

- Dazzling Ray uses the wielder's [spell save DC](https://bg3.wiki/wiki/Spell_save_DC) rather than their [weapon action DC](https://bg3.wiki/wiki/Weapon_action_DC) and does not involve an attack roll. Consequently, it does not count as an attack for [Extra Attack](https://bg3.wiki/wiki/Extra_Attack).
- When casting Recast Dazzling Ray, the wielder makes a hidden [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 14 [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to avoid being [Burned](https://bg3.wiki/wiki/Burning) for 2 turns.
- When the wielder is burned, they immediately take 1d4 [Fire](https://bg3.wiki/wiki/Fire) which may break their concentration on Dazzling Ray.

## Bugs

- The saving throw to avoid being burned is incorrectly attributed to the target of the attack, rather than the attacker, in the combat log.
