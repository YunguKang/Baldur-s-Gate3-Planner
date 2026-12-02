---
id: razor-gale
title_en: Razor Gale
section: features/actions
source_url: https://bg3.wiki/wiki/Razor_Gale
source_revision: 447198
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Sources of Slashing damage
- Bugs
uids:
- Zone_Mag_WeaponAction_RazorGale
properties:
  Cost: Action
  Damage: Normal weapon damage + Proficiency bonus Slashing
  Details:
  - 'Melee Weapon Attack Roll (On Miss: Targets still take half damage.)'
  - 'AoE: 4 m (13 ft) Cone'
  - 'Targets: All non-allied creatures and objects in the AoE'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Razor Gale

**Razor Gale** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Larethian's Wrath](https://bg3.wiki/wiki/Larethian%27s_Wrath).

## Description

Swing your weapon in a cyclone of steel that deals razorblade-sharp damage to all enemies within range.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage**: Normal weapon damage+ [Proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) [Slashing](https://bg3.wiki/wiki/Slashing)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) (On Miss: Targets still take half damage.)
  - AoE: 4 m (13 ft) Cone
  - Targets: All non-allied creatures and objects in the AoE
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Must be [proficient](https://bg3.wiki/wiki/Proficient) with weapon

## Technical details

UID

`Zone_Mag_WeaponAction_RazorGale`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## How to learn

Granted by items:

- [Larethian's Wrath](https://bg3.wiki/wiki/Larethian%27s_Wrath)

## Notes

- Unlike [Cleave](https://bg3.wiki/wiki/Cleave), Razor Gale does not have a maximum number of targets, nor is its damage halved.
- Instead, the weapon damage is halved *on a miss*. Same as Cleave's halved damage, bonus damage from sources like [Great Weapon Master: All In](https://bg3.wiki/wiki/Great_Weapon_Master:_All_In) or [Rage](https://bg3.wiki/wiki/Rage) is not halved.

## Bugs

- This action does not trigger [weapon functors](https://bg3.wiki/wiki/List_of_weapons_with_weapon_functors).
