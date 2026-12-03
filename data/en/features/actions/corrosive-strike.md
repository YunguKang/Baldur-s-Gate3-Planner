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

**Corrosive Strike** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Corrosive Flail](../../equipment/weapons/corrosive-flail.md).

## Description

Deal additional [Acid](../../core-rules/damage-types/acid.md) damage equal to your [Proficiency Bonus](../../core-rules/proficiency.md). On a hit, create a pool of acid around the target which reduces [Armour Class](../../core-rules/armour-class.md) by 2.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Acid](../../core-rules/damage-types/acid.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - Creates Area: Acid
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_CorrosiveStrike`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Area: Acid

**[Acid](../../core-rules/surfaces/acid-surface.md)**Duration: 3 turnsAoE: 1.5 m (5 ft) Radius Reduces [Armour Class](../../core-rules/armour-class.md) by 2. Type: [Surface](../../core-rules/areas.md) Condition: Acid **[Acid](../../conditions/acid-condition.md)**Duration: Whilst on surface • Reduces [Armour Class](../../core-rules/armour-class.md) by 2.

## How to learn

Granted by items:

- [Corrosive Flail](../../equipment/weapons/corrosive-flail.md)

## Notes

- This action is actually an AoE attack. After striking the main target, an additional attack is made against *every* creature and object within the 1.5 m (5 ft) surface radius around that target, including allies. Additional acid pools are then spawned for each creature and object struck this way.
