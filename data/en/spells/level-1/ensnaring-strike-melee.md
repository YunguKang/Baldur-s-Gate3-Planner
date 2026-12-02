---
id: ensnaring-strike-melee
title_en: Ensnaring Strike (Melee)
section: spells/level-1
source_url: https://bg3.wiki/wiki/Ensnaring_Strike_(Melee)
source_revision: 418244
source_lastmod: '2026-11-28T13:21:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Strength saving throws
- Melee weapon attacks
- Actions
- Bonus actions
- Sources of Piercing damage
- Bugs
uids:
- Target_EnsnaringStrike
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 1 Spell Slot
  'Damage: 1~6': Normal weapon damage + 1d6 Piercing (Per turn)
  Details:
  - Melee Weapon Attack Roll
  - STR Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# Ensnaring Strike (Melee)

> For the ranged version of this spell, see [Ensnaring Strike (Ranged)](https://bg3.wiki/wiki/Ensnaring_Strike_(Ranged)).

**Ensnaring Strike (Melee)** is a [level 1 conjuration spell](https://bg3.wiki/wiki/Spells). This spell allows spellcasters to use melee weapon attacks to ensnare enemies with thorny vines and deal Piercing damage to them each turn.

## Description

Your attack summons thorny vines that possibly [Ensnare](https://bg3.wiki/wiki/Ensnared_(Ensnaring_Strike)) your target.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Cost on hit**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 1~6**: Normal weapon damage+ 1d6 [Piercing](https://bg3.wiki/wiki/Piercing) (Per turn)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Melee: 1.5 m (5 ft)
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): [Ensnared](https://bg3.wiki/wiki/Ensnared_(Ensnaring_Strike)) condition deals an extra 1d6 [Piercing](https://bg3.wiki/wiki/Piercing) damage per level.

## Technical details

UID

`Target_EnsnaringStrike`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Ensnared (Ensnaring Strike)

**[Ensnared](https://bg3.wiki/wiki/Ensnared_(Ensnaring_Strike))**

Duration: 10 turns

- Cannot move and takes 1d6 [Piercing](https://bg3.wiki/wiki/Piercing) damage per turn.
- [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) against the creature have [Advantage](https://bg3.wiki/wiki/Advantage), while the creature's Attack Rolls and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) have [Disadvantage](https://bg3.wiki/wiki/Disadvantage).
- Remove when [Helped](https://bg3.wiki/wiki/Help).

## How to learn

Granted by items:

- [Thorn Blade](https://bg3.wiki/wiki/Thorn_Blade) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))

This spell is a variation of:<br>[Ensnaring Strike](https://bg3.wiki/wiki/Ensnaring_Strike)

## Notes

- This spell pairs well with the [Ranger's](https://bg3.wiki/wiki/Ranger) [Favoured Enemy](https://bg3.wiki/wiki/Favoured_Enemy) passive [Bounty Hunter](https://bg3.wiki/wiki/Bounty_Hunter).

## Bugs

- When upcast to level 3 and 4, the level 2 version of Ensnared is incorrectly applied.
