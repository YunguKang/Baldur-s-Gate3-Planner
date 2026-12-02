---
id: ensnaring-strike
title_en: Ensnaring Strike
section: spells/level-1
source_url: https://bg3.wiki/wiki/Ensnaring_Strike
source_revision: 437999
source_lastmod: '2026-11-28T13:23:48Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Strength saving throws
- Actions
- Bonus actions
- Sources of Piercing damage
uids:
- Projectile_EnsnaringStrike_Container
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 1 Spell Slot
  'Damage: 1~6': Normal weapon damage + 1d6 Piercing (Per turn)
  Details:
  - Attack Roll
  - STR Save (Spell save DC)
  - Concentration
---

# Ensnaring Strike

**Ensnaring Strike** is a [level 1 conjuration spell](https://bg3.wiki/wiki/Spells). This spell allows spellcasters to use weapon attacks to ensnare enemies with thorny vines and deal [Piercing](https://bg3.wiki/wiki/Piercing) damage to them each turn.

## Description

Your attack summons thorny vines that possibly [Ensnare](https://bg3.wiki/wiki/Ensnared_(Ensnaring_Strike)) your target.

Ensnared creatures cannot move and take 1d6 [Piercing](https://bg3.wiki/wiki/Piercing) damage at the start of each turn. An ally can use their [Help](https://bg3.wiki/wiki/Help) action to try and tear away the vines.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Cost on hit**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 1~6**: Normal weapon damage+ 1d6 [Piercing](https://bg3.wiki/wiki/Piercing) (Per turn)
- **Details**
  - [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): [Ensnared](https://bg3.wiki/wiki/Ensnared_(Ensnaring_Strike)_(condition)) condition deals an extra 1d6 [Piercing](https://bg3.wiki/wiki/Piercing) damage per level.

## Technical details

UID

`Projectile_EnsnaringStrike_Container`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Variants

- [Ensnaring Strike (Ranged)](https://bg3.wiki/wiki/Ensnaring_Strike_(Ranged))
- [Ensnaring Strike (Melee)](https://bg3.wiki/wiki/Ensnaring_Strike_(Melee))

## Condition: Ensnared (Ensnaring Strike)

**[Ensnared](https://bg3.wiki/wiki/Ensnared_(Ensnaring_Strike))**

Duration: 10 turns

- Cannot move and takes 1d6 [Piercing](https://bg3.wiki/wiki/Piercing) damage per turn.
- [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) against the creature have [Advantage](https://bg3.wiki/wiki/Advantage), while the creature's Attack Rolls and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) have [Disadvantage](https://bg3.wiki/wiki/Disadvantage).
- Remove when [Helped](https://bg3.wiki/wiki/Help).

## How to learn

Classes:

- Class level 2: [Ranger](https://bg3.wiki/wiki/Ranger)
- Class level 3: [Oath of the Ancients](https://bg3.wiki/wiki/Oath_of_the_Ancients) (Oath Spell)

## Notes

- Ensnaring Strike triggers [Extra Attack](https://bg3.wiki/wiki/Extra_Attack).
- Ensnaring Strike pairs well with [Bounty Hunter](https://bg3.wiki/wiki/Bounty_Hunter) or [Sharpened Snare Cuirass](https://bg3.wiki/wiki/Sharpened_Snare_Cuirass).
