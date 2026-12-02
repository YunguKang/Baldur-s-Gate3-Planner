---
id: bloodletting
title_en: Bloodletting
section: features/actions
source_url: https://bg3.wiki/wiki/Bloodletting
source_revision: 437741
source_lastmod: '2026-11-28T13:28:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Weapon actions
- Melee weapon attacks
- Actions
- Sources of Necrotic damage
uids:
- Target_MAG_WeaponAction_Leech
properties:
  Cost: Action
  'Damage: 1~6 + modifiers': Normal weapon damage + Proficiency bonus Weapon + 1d6 Necrotic
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Bloodletting

**Bloodletting** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Artificial Leech (+1)](https://bg3.wiki/wiki/Artificial_Leech_(%2B1)) that deals additional [Necrotic](https://bg3.wiki/wiki/Necrotic) damage and makes the target [bleed](https://bg3.wiki/wiki/Bleeding_(condition)). It cannot be used by player characters, even with the weapon equipped.

## Description

Pierce an enemy's flesh and possible make them [Bleed](https://bg3.wiki/wiki/Bleeding). Some [undead](https://bg3.wiki/wiki/Undead) and [constructs](https://bg3.wiki/wiki/Construct) can't suffer bleeding.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~6 + modifiers**: Normal weapon damage+ [Proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) [Weapon](https://bg3.wiki/wiki/Weapon)+ 1d6 [Necrotic](https://bg3.wiki/wiki/Necrotic)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: Normal weapon range
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Must be [proficient](https://bg3.wiki/wiki/Proficient) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_Leech`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Bleeding

**[Bleeding](https://bg3.wiki/wiki/Bleeding)**

Duration: 2 turns

- Takes 2 [Slashing](https://bg3.wiki/wiki/Slashing)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage at the start of each turn and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by healing.

## How to learn

Granted by items:

- [Artificial Leech (+1)](https://bg3.wiki/wiki/Artificial_Leech_(%2B1))
