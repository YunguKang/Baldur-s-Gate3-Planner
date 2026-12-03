---
id: rush-attack
title_en: Rush Attack
section: features/actions
source_url: https://bg3.wiki/wiki/Rush_Attack
source_revision: 374223
source_lastmod: '2026-11-28T13:23:48Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Strength saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Piercing damage
- Rush actions
uids:
- Rush_SpringAttack
properties:
  Cost: Action
  'Damage: 1~4 + modifiers': 1d4 + Strength or Dexterity modifier Piercing
  Details:
  - Melee Weapon Attack Roll
  - STR Save (Weapon action DC)
  - 'Range: 9 m (30 ft)'
  - 'Targets: First non-allied creature or object in the charge path'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Rush Attack

**Rush Attack** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to characters [proficient](../../core-rules/proficiency.md) in and wielding a [glaive](../../equipment/other/glaives.md), [halberd](../../equipment/other/halberds.md), [longsword](../../equipment/other/longswords.md), [pike](../../equipment/other/pikes.md), [spear](../../equipment/other/spears.md), or [trident](../../equipment/other/tridents.md) in their main hand.

## Description

Charge forward and attack the first enemy in your way, possibly pushing them [Off Balance](../../conditions/off-balance.md).

Doesn't provoke Opportunity Attacks.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~4 + modifiers**: 1d4 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))
  - Range: 9 m (30 ft)
  - Targets: First non-allied creature or object in the charge path
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Rush_SpringAttack`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Off Balance

**[Off Balance](../../conditions/off-balance.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))

- The affected entity has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Ability Checks](../../core-rules/abilities.md), and [Attack Rolls](../../core-rules/attacks.md) against the entity have [Advantage](../../core-rules/advantage.md).
- Removed by taking damage or when [Helped](help.md).

## How to learn

Granted by wielding the following weapon types with [proficiency](../../core-rules/proficiency.md):

- [Glaives](../../equipment/other/glaives.md)
- [Halberds](../../equipment/other/halberds.md)
- [Longswords](../../equipment/other/longswords.md)
- [Pikes](../../equipment/other/pikes.md)
- [Spears](../../equipment/other/spears.md)
- [Tridents](../../equipment/other/tridents.md)
