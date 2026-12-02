---
id: profane-scourge
title_en: Profane Scourge
section: features/actions
source_url: https://bg3.wiki/wiki/Profane_Scourge
source_revision: 414706
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Weapon actions
- Strength saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Slashing damage
- Bugs
uids:
- Target_MAG_WeaponAction_UndyingSubjugation
properties:
  Cost: Action
  'Damage: 2~12 + modifiers': Normal weapon damage + Proficiency bonus Slashing + 2d6 Slashing (Conditional)
  Details:
  - Melee Weapon Attack Roll
  - STR Save (Weapon action DC + 2)
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Profane Scourge

**Profane Scourge** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [The Undead Bane](../../equipment/weapons/the-undead-bane.md).

## Description

Strike with subjugating fury, adding your [proficiency bonus](../../core-rules/proficiency.md) to the damage roll. If you hit a [fiend](../../races/fiend.md) or [undead](../../races/undead.md) creature, deal an additional 2d6 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage and possibly [Bane](../../conditions/bane-condition.md) it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12 + modifiers**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 2d6 [Slashing](../../core-rules/damage-types/slashing.md) (Conditional)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)
  - Range: Normal weapon range
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_UndyingSubjugation`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Bane

**[Bane](../../conditions/bane-condition.md)**

Duration: 3 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- Has a **-1d4** penalty to [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Granted by items:

- [The Undead Bane](../../equipment/weapons/the-undead-bane.md)

## Notes

- Against targets other than fiends or undead, you still get the [proficiency bonus](../../core-rules/proficiency.md) [Slashing](../../core-rules/damage-types/slashing.md) damage, but neither the 2d6 [Slashing](../../core-rules/damage-types/slashing.md) damage, nor the [Bane](../../conditions/bane-condition.md) effect.

## Bugs

- A saving throw roll is still made by non-fiend/non-undead creatures, but otherwise has no effect.
  - Due to a bug in the reactions processing, [Bane](../../conditions/bane-condition.md) is applied even if the target is neither fiend or undead when the target fails this saving throw because of a [Bend Luck](bend-luck.md), [Cosmic Omen of Woe: Saving Throw](https://bg3.wiki/wiki/Cosmic_Omen_of_Woe:_Saving_Throw), [Cutting Words](../passive/cutting-words.md), or [Portent](../passive/portent.md) reaction.
