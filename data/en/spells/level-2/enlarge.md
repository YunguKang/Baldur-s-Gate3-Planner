---
id: enlarge
title_en: Enlarge
section: spells/level-2
source_url: https://bg3.wiki/wiki/Enlarge
source_revision: 445134
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Transmutation spells
- Actions
- Bugs
uids:
- Target_Enlarge
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'Range: 9 m (30 ft)'
  - Concentration
---

# Enlarge

> See also: [Enlarge (duergar)](https://bg3.wiki/wiki/Enlarge_(duergar))

**Enlarge** is a [level 2 transmutation spell](https://bg3.wiki/wiki/Spells). This spell allows spellcasters to increase a creature's body size. Affected creatures deal more damage with their weapons and gain [Advantage](https://bg3.wiki/wiki/Advantage) on [Strength](https://bg3.wiki/wiki/Strength) [Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).

## Description

Make a creature larger.

Its weapons deal an extra **1d4** damage. It has [Advantage](https://bg3.wiki/wiki/Advantage) on [Strength](https://bg3.wiki/wiki/Strength) [Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - Range: 9 m (30 ft)
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Enlarge`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Enlarged

**[Enlarged](https://bg3.wiki/wiki/Enlarged)**

Duration: 10 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- [Size](https://bg3.wiki/wiki/Size) is increased.
- Weapon attacks deal **1d4** more damage. Has [Advantage](https://bg3.wiki/wiki/Advantage) on [Strength](https://bg3.wiki/wiki/Strength) [Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).

## How to learn

This spell is a variation of:<br>[Enlarge/Reduce](https://bg3.wiki/wiki/Enlarge/Reduce)

## Notes

- The [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) only applies when the spell is cast on a non-party member.
- When [duergar](https://bg3.wiki/wiki/Duergar) cast this spell as a racial ability, it can only be cast once per [Long Rest](https://bg3.wiki/wiki/Long_Rest) but notably does not require [Concentration](https://bg3.wiki/wiki/Concentration) as of [Patch 3](https://bg3.wiki/wiki/Patch_Notes).
- Enlarge increases the target creature's [size](https://bg3.wiki/wiki/Creature_Size) to the next higher category. For example, a [Medium](https://bg3.wiki/wiki/Medium) creature becomes [Large](https://bg3.wiki/wiki/Large). This also increases the scale of the creature's model by 33%.
- Enlarged creatures can [Shove](https://bg3.wiki/wiki/Shove) significantly heavier objects. Refer to [max shove weight](https://bg3.wiki/wiki/Shove#Max_weight) for details.
- On the other hand, Enlarge does not affect the weight of objects that can be [Thrown](https://bg3.wiki/wiki/Throw) or wielded as a [Improvised Melee Weapon](https://bg3.wiki/wiki/Improvised_Melee_Weapon).
- Enlarge also increases the weight of the target creature to 2.35 × original weight. If the new weight is below the minimum weight of the new size category (e.g. 200 kg if increased to [Large](https://bg3.wiki/wiki/Large)), the weight is set to the minimum value for that category. See [Creature Size](https://bg3.wiki/wiki/Creature_Size) for more information.
- The incantations for Enlarge are *Gigans* ("Giant") and *Extende* ("Extend").

## Bugs

- Despite not being mentioned in the condition description, unarmed attacks, but not those made while transformed by Wild Shape, are affected by Enlarge.
