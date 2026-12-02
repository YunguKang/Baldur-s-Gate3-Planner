---
id: bears-endurance
title_en: Bear's Endurance
section: spells/level-2
source_url: https://bg3.wiki/wiki/Bear's_Endurance
source_revision: 393711
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Actions
- Bugs
uids:
- Target_EnhanceAbility_BearsEndurance
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# Bear's Endurance

**Bear's Endurance** is a [level 2 transmutation spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to bestow upon a creature the fortitude of a bear. Affected creatures gain [Temporary Hit Points](https://bg3.wiki/wiki/Hit_Points#Temporary_Hit_Points) and [Advantage](https://bg3.wiki/wiki/Advantage) on [Constitution](https://bg3.wiki/wiki/Constitution) [Checks](https://bg3.wiki/wiki/Ability_Check).

## Description

Creature gains [Advantage](https://bg3.wiki/wiki/Advantage) on [Constitution](https://bg3.wiki/wiki/Constitution) [Checks](https://bg3.wiki/wiki/Ability_Check) and gains 7 [Temporary Hit Points](https://bg3.wiki/wiki/Hit_Points#Temporary_Hit_Points).

Can only have temporary hit points from one source.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - Melee: 1.5 m (5 ft)
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): When this Spell is cast at 3rd level or higher, you can target an additional creature for each spell slot level above 2nd.

## Technical details

UID

`Target_EnhanceAbility_BearsEndurance`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Bear's Endurance

**[Bear's Endurance](https://bg3.wiki/wiki/Bear%27s_Endurance_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- Has [Advantage](https://bg3.wiki/wiki/Advantage) on [Constitution](https://bg3.wiki/wiki/Constitution) [Checks](https://bg3.wiki/wiki/Ability_Check).
- Gain 7 [Temporary Hit Points](https://bg3.wiki/wiki/Hit_Points#Temporary_Hit_Points).

## How to learn

This spell is a variation of:<br>[Enhance Ability](https://bg3.wiki/wiki/Enhance_Ability)

## Bugs

- The temporary hit points lack a `StackPriority` and as such are overridden by any other source of temporary hit points, even if the new source is of a lesser value.
