---
id: corrosive-strike
title_en: Corrosive Strike
section: features/actions
source_url: https://bg3.wiki/wiki/Corrosive_Strike
source_revision: 393064
source_lastmod: '2026-11-28T13:24:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Sources of Acid damage
uids:
- Target_MAG_WeaponAction_CorrosiveStrike
properties:
  Cost: Action
  Damage: Normal weapon damage + Proficiency bonus Acid
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'Creates Area: Acid'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Corrosive Strike

**Corrosive Strike** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Corrosive Flail](https://bg3.wiki/wiki/Corrosive_Flail).

## Description

Deal additional [Acid](https://bg3.wiki/wiki/Acid) damage equal to your [Proficiency Bonus](https://bg3.wiki/wiki/Proficiency_Bonus). On a hit, create a pool of acid around the target which reduces [Armour Class](https://bg3.wiki/wiki/Armour_Class) by 2.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage**: Normal weapon damage+ [Proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) [Acid](https://bg3.wiki/wiki/Acid)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: Normal weapon range
  - Creates Area: Acid
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Must be [proficient](https://bg3.wiki/wiki/Proficient) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_CorrosiveStrike`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Area: Acid

**[Acid](https://bg3.wiki/wiki/Acid_(surface))**Duration: 3 turnsAoE: 1.5 m (5 ft) Radius Reduces [Armour Class](https://bg3.wiki/wiki/Armour_Class) by 2. Type: [Surface](https://bg3.wiki/wiki/Area#Surface) Condition: Acid **[Acid](https://bg3.wiki/wiki/Acid_(condition))**Duration: Whilst on surface • Reduces [Armour Class](https://bg3.wiki/wiki/Armour_Class) by 2.

## How to learn

Granted by items:

- [Corrosive Flail](https://bg3.wiki/wiki/Corrosive_Flail)

## Notes

- This action is actually an AoE attack. After striking the main target, an additional attack is made against *every* creature and object within the 1.5 m (5 ft) surface radius around that target, including allies. Additional acid pools are then spawned for each creature and object struck this way.
