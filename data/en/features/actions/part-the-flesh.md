---
id: part-the-flesh
title_en: Part the Flesh
section: features/actions
source_url: https://bg3.wiki/wiki/Part_the_Flesh
source_revision: 444654
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Constitution saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Necrotic damage
- Bugs
uids:
- Target_MAG_WeaponAction_Fleshrend
properties:
  Cost: Action
  Damage: Normal weapon damage + Proficiency bonus Necrotic
  Details:
  - Melee Weapon Attack Roll
  - CON Save (Weapon action DC + 2)
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Part the Flesh

**Part the Flesh** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Fleshrender](../../equipment/weapons/fleshrender.md).

## Description

Thrust forward with diabolical precision, possibly stymying your target's ability to heal.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)
  - Melee: 1.5 m (5 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_Fleshrend`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Rended Flesh

**[Rended Flesh](../../conditions/rended-flesh.md)**

Duration: 3 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- Affected entity can't be healed.

## How to learn

Granted by items:

- [Fleshrender](../../equipment/weapons/fleshrender.md)

## Bugs

- The tooltip incorrectly states that this weapon action deals proficicency bonus of both [Weapon](../../equipment/weapons/weapons.md) damage, as well as [Necrotic](../../core-rules/damage-types/necrotic.md) damage, but it only deals the Necrotic damage.
