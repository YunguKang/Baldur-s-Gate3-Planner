---
id: colossal-onslaught
title_en: Colossal Onslaught
section: features/actions
source_url: https://bg3.wiki/wiki/Colossal_Onslaught
source_revision: 447197
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Bugs
uids:
- Zone_Mag_WeaponAction_GiantBlade
properties:
  Cost: Action
  Damage: Normal weapon damage + Proficiency bonus Weapon
  Details:
  - 'Melee Weapon Attack Roll (On Miss: Targets still take half damage.)'
  - 'AoE: 6 m (20 ft) Line'
  - 'Targets: All non-allied creatures or objects in the AoE'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Colossal Onslaught

**Colossal Onslaught** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Jorgoral's Greatsword](../../equipment/weapons/jorgorals-greatsword.md).

## Description

Channel your mettlesome strength and strike all creatures in a line, dealing bonus [Slashing](../../core-rules/damage-types/slashing.md) damage equal to your [proficiency bonus](../../core-rules/proficiency.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Weapon](../../equipment/weapons/weapons.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md) (On Miss: Targets still take half damage.)
  - AoE: 6 m (20 ft) Line
  - Targets: All non-allied creatures or objects in the AoE
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Zone_Mag_WeaponAction_GiantBlade`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## How to learn

Granted by items:

- [Jorgoral's Greatsword](../../equipment/weapons/jorgorals-greatsword.md)

## Notes

- The Colossal Onslaught attack benefits from damage riders including the +10 damage bonus from [Great Weapon Master](../../feats/feats.md), and while the weapon attack damage is halved on a miss the bonus damage is not, making this a useful room-sweeper.

## Bugs

- This action does not trigger [weapon functors](https://bg3.wiki/wiki/List_of_weapons_with_weapon_functors).
