---
id: banishment
title_en: Banishment
section: spells/level-4
source_url: https://bg3.wiki/wiki/Banishment
source_revision: 363558
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Abjuration spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Charisma saving throws
- Actions
- Bugs
uids:
- Target_Banishment
properties:
  Cost: Action + Level 4 Spell Slot
  Details:
  - CHA Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Banishment

**Banishment** is a [level 4 abjuration spell](../spells.md). It allows spellcasters to temporarily send a target to another plane of existence.

## Description

Temporarily [Banish](../../conditions/banished.md) your target to another plane of existence.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 4 Spell Slot](../spells.md)
- **Details**
  - [CHA](../../core-rules/abilities/charisma.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Affect an additional target per level.

## Technical details

UID

`Target_Banishment`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Banished

**[Banished](../../conditions/banished.md)**

Duration: 2 turns

[CHA](../../core-rules/abilities/charisma.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Banished from this plane of existence.
- Can't be targeted.
- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md)

## How to learn

Classes:

- Class level 7: [Cleric](../../classes/cleric.md), [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), and [Wizard](../../classes/wizard.md)
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 4 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Banishment](https://bg3.wiki/wiki/Scroll_of_Banishment) to their spellbooks.

## Notes

- The incantation for Banishment is **Expellum Te**, Latin for *"I will expel you"* or **Iacto Te**, Latin for *"I throw/toss you"*.

## Bugs

- Upcast versions of this spell gain the ability to target multiple creatures, but as the spell lacks the SpellFlag `IgnorePreviouslyPickedEntities` the same creature can be selected multiple times, requiring a saving throw for each time they were selected.
