---
id: edge-of-darkness
title_en: Edge of Darkness
section: features/actions
source_url: https://bg3.wiki/wiki/Edge_of_Darkness
source_revision: 428706
source_lastmod: '2026-11-28T13:24:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Bugs
uids:
- Target_DEN_Apprentice_DaggerOfShar_Spell
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Targets: Every creature and item in the AoE'
  - 'Creates Area: Darkness'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Edge of Darkness

**Edge of Darkness** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Shar's Spear of Evening](../../equipment/weapons/shars-spear-of-evening.md).

## Description

Create a cloud of Darkness while you attack.*[See Notes]*

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - AoE: 3 m (10 ft) Radius
  - Targets: Every creature and item in the AoE
  - Creates Area: Darkness
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_DEN_Apprentice_DaggerOfShar_Spell`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Area: Darkness

**[Darkness](../../core-rules/surfaces/darkness-cloud.md)**Duration: 3 turnsAoE: 3 m (10 ft) Radius A shroud of magical darkness that Heavily Obscures and Blinds creatures within. Creatures cannot make ranged attacks into or out of the darkness. Type: [Cloud](../../core-rules/areas.md) Condition: Blinded **[Blinded](../../conditions/blinded.md)**Duration: Whilst on surface • Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).<br>• Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## How to learn

Granted by items:

- [Shar's Spear of Evening](../../equipment/weapons/shars-spear-of-evening.md)

## Notes

- This action is actually an AoE attack. After striking the main target, an additional attack is made against *every* creature and object within the 3 m (10 ft) cloud radius around that target, including allies.
- On-hit reactions such as [Divine Smite](divine-smite.md) can be applied to each creature hit by this action (at the cost of multiple spell slots, in the case of Divine Smite).

## Bugs

- The in-game tooltip for this action is inaccurate and missing key information about it being an AoE attack.
- The tooltip claims there is an associated [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md), but this is not true.
