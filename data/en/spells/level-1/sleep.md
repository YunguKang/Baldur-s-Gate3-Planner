---
id: sleep
title_en: Sleep
section: spells/level-1
source_url: https://bg3.wiki/wiki/Sleep
source_revision: 433002
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
uids:
- Target_Sleep
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Targets: Creatures with cumulative HP less than 24'
---

# Sleep

**Sleep** is a [level 1 enchantment spell](https://bg3.wiki/wiki/Spells). It allows the spellcaster to temporarily make conscious creatures fall into a deep slumber.

## Description

Put creatures into a magical slumber. Select targets up to a combined 24 [Hit Points](https://bg3.wiki/wiki/Hit_Points).

The condition ends upon taking damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - Range: 18 m (60 ft)
  - Targets: Creatures with cumulative HP less than 24

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Affect creatures with more hit points at higher levels. The total hit points of creatures this spell can affect is increased by 8 hit points per level.

## Technical details

UID

`Target_Sleep`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Sleeping

**[Sleeping](https://bg3.wiki/wiki/Sleeping)**

Duration: 2 turns

- A sleeping creature cannot move or act.
- Moreover, the creature automatically fails [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) against it have [Advantage](https://bg3.wiki/wiki/Advantage), and any attack that hits the creature is a [critical hit](https://bg3.wiki/wiki/Critical_hit) if the attacker is within 1.5 m (5 ft) of the creature.
- Removed by taking damage, becoming [Wet](https://bg3.wiki/wiki/Wet), receiving [Help](https://bg3.wiki/wiki/Help) or being [Shoved](https://bg3.wiki/wiki/Shove).

## How to learn

Classes:

- Class level 1: [Bard](https://bg3.wiki/wiki/Bard), [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Wizard](https://bg3.wiki/wiki/Wizard), [Knowledge Domain](https://bg3.wiki/wiki/Knowledge_Domain) (Domain Spell), [The Archfey](https://bg3.wiki/wiki/The_Archfey), and [Draconic Bloodline](https://bg3.wiki/wiki/Draconic_Bloodline) (Brass/Fire Ancestry)
- Class level 3: [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster) and [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight)

Granted by features:

- [Magic Initiate: Bard](https://bg3.wiki/wiki/Magic_Initiate:_Bard)
- [Magic Initiate: Sorcerer](https://bg3.wiki/wiki/Magic_Initiate:_Sorcerer)
- [Magic Initiate: Wizard](https://bg3.wiki/wiki/Magic_Initiate:_Wizard)

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Sleep](https://bg3.wiki/wiki/Scroll_of_Sleep) to their spellbooks.

## Notes

- This spell cannot be used against [Undead](https://bg3.wiki/wiki/Undead) or creatures immune to magical sleep. Magical sleep immunity is most commonly seen among races with [Fey Ancestry](https://bg3.wiki/wiki/Fey_Ancestry). For those not born with this immunity, an [Elixir of Peerless Focus](https://bg3.wiki/wiki/Elixir_of_Peerless_Focus) grants the same benefit.
- This spell cannot be used against any creature already affected by [Unconscious](https://bg3.wiki/wiki/Unconscious_(status_group)).
