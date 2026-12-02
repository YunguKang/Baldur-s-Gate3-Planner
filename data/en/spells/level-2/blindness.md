---
id: blindness
title_en: Blindness
section: spells/level-2
source_url: https://bg3.wiki/wiki/Blindness
source_revision: 431666
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Necromancy spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Constitution saving throws
- Actions
- Bugs
uids:
- Target_Blindness
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - CON Save
  - 'Range: 18 m (60 ft)'
---

# Blindness

**Blindness** is a [level 2 necromancy spell](../spells.md). It allows spellcasters to magically [Blind](https://bg3.wiki/wiki/Blindness_(condition)) a targeted hostile creature.

## Description

[Blind](https://bg3.wiki/wiki/Blindness_(condition)) a creature. [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md) and the foe attacks with [Disadvantage](../../core-rules/advantage.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Affects an additional target for each spell slot level above 2nd.

## Technical details

UID

`Target_Blindness`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Blindness

**[Blindness](https://bg3.wiki/wiki/Blindness_(condition))**

Duration: 10 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).
- At the end of each turn, the affected creature rolls a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) against the [Spell Save DC](../../core-rules/dice-rolls.md) of the caster. If successful, the condition is removed.

## How to learn

Classes:

- Class level 3: [Bard](../../classes/bard.md), [Cleric](../../classes/cleric.md), [Sorcerer](../../classes/sorcerer.md), [Wizard](../../classes/wizard.md), [The Fiend](../../classes/subclasses/the-fiend.md), [Circle of the Spores](../../classes/subclasses/circle-of-the-spores.md) (Circle Spell), and [Death Domain](../../classes/subclasses/death-domain.md) (Domain Spell)
- Class level 8: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) and [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 2 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Blindness](https://bg3.wiki/wiki/Scroll_of_Blindness) to their spellbooks.

## Notes

- See also [Blind Immunity](../../features/passive/blind-immunity.md).
- Blindness is one of a relatively small number of spells that can apply a disabling effect without requiring [Concentration](../../core-rules/concentration.md) be maintained.
- The incantation for Blindness is *Caeco Te*, Latin for "I blind you".

## Bugs

- Upcast versions of this spell gain the ability to target multiple creatures, but as the spell lacks the SpellFlag `IgnorePreviouslyPickedEntities` the same creature can be selected multiple times, requiring a saving throw for each time they are selected.
- The in-game tooltip incorrectly links the word 'Blind' to the [Blinded](../../conditions/blinded.md) condition.
