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

**Profane Scourge** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [The Undead Bane](https://bg3.wiki/wiki/The_Undead_Bane).

## Description

Strike with subjugating fury, adding your [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) to the damage roll. If you hit a [fiend](https://bg3.wiki/wiki/Fiend) or [undead](https://bg3.wiki/wiki/Undead) creature, deal an additional 2d6 [Slashing](https://bg3.wiki/wiki/Slashing)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage and possibly [Bane](https://bg3.wiki/wiki/Bane_(condition)) it.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~12 + modifiers**: Normal weapon damage+ [Proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) [Slashing](https://bg3.wiki/wiki/Slashing)+ 2d6 [Slashing](https://bg3.wiki/wiki/Slashing) (Conditional)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC) + 2)
  - Range: Normal weapon range
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Must be [proficient](https://bg3.wiki/wiki/Proficient) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_UndyingSubjugation`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Bane

**[Bane](https://bg3.wiki/wiki/Bane_(condition))**

Duration: 3 turns

[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC) + 2)

- Has a **-1d4** penalty to [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).

## How to learn

Granted by items:

- [The Undead Bane](https://bg3.wiki/wiki/The_Undead_Bane)

## Notes

- Against targets other than fiends or undead, you still get the [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) [Slashing](https://bg3.wiki/wiki/Slashing) damage, but neither the 2d6 [Slashing](https://bg3.wiki/wiki/Slashing) damage, nor the [Bane](https://bg3.wiki/wiki/Bane_(condition)) effect.

## Bugs

- A saving throw roll is still made by non-fiend/non-undead creatures, but otherwise has no effect.
  - Due to a bug in the reactions processing, [Bane](https://bg3.wiki/wiki/Bane_(condition)) is applied even if the target is neither fiend or undead when the target fails this saving throw because of a [Bend Luck](https://bg3.wiki/wiki/Bend_Luck), [Cosmic Omen of Woe: Saving Throw](https://bg3.wiki/wiki/Cosmic_Omen_of_Woe:_Saving_Throw), [Cutting Words](https://bg3.wiki/wiki/Cutting_Words), or [Portent](https://bg3.wiki/wiki/Portent) reaction.
