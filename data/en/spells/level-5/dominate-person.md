---
id: dominate-person
title_en: Dominate Person
section: spells/level-5
source_url: https://bg3.wiki/wiki/Dominate_Person
source_revision: 429733
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Enchantment spells
- Spells that can be transcribed
- Wisdom saving throws
- Actions
- Bugs
uids:
- Target_DominatePerson
properties:
  Cost: Action + Level 5 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Dominate Person

**Dominate Person** is a [level 5 enchantment spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to force a [humanoid](https://bg3.wiki/wiki/Humanoid) to temporarily fight as an ally.

## Description

[Dominate](https://bg3.wiki/wiki/Dominated) a nearby humanoid. Allies are unaffected.

Every time the creature takes damage, it may repeat the [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) against your domination.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 5 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws)
  - Range: 18 m (60 ft)
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_DominatePerson`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Dominated

**[Dominated](https://bg3.wiki/wiki/Dominated)**

Duration: 10 turns

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity will follow and fight alongside the caster of this spell.
- Every time it takes damage, it may break the caster's control over it with a successful Wisdom [Saving Throw](https://bg3.wiki/wiki/Saving_Throw).

## How to learn

Classes:

- Class level 9: [Bard](https://bg3.wiki/wiki/Bard), [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Wizard](https://bg3.wiki/wiki/Wizard), [The Archfey](https://bg3.wiki/wiki/The_Archfey), [The Great Old One](https://bg3.wiki/wiki/The_Great_Old_One), [Trickery Domain](https://bg3.wiki/wiki/Trickery_Domain) (Domain Spell), and [Knowledge Domain](https://bg3.wiki/wiki/Knowledge_Domain) (Domain Spell)

Granted by items:

- [Nymph Cloak](https://bg3.wiki/wiki/Nymph_Cloak) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 5 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Dominate Person](https://bg3.wiki/wiki/Scroll_of_Dominate_Person) to their spellbooks.

## Notes

- Dominated characters follow the caster and fight the caster's enemies, but are not directly controllable like a normal summon or party member.

## Bugs

- Both the level 10 Enchantment Wizard feature [Split Enchantment](https://bg3.wiki/wiki/Split_Enchantment) and the Sorcerer feature [Metamagic: Twinned Spell](https://bg3.wiki/wiki/Metamagic:_Twinned_Spell) allow the caster to target two humanoids with this spell, but only dominates one - even with failed saves - as the second instance of domination ends the effect of the first.
