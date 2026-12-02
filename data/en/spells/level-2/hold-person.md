---
id: hold-person
title_en: Hold Person
section: spells/level-2
source_url: https://bg3.wiki/wiki/Hold_Person
source_revision: 429155
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Wisdom saving throws
- Actions
uids:
- Target_HoldPerson
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Hold Person

> For the equivalent [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) Monk spell, see [Clench of the North Wind](../../features/actions/clench-of-the-north-wind.md).

**Hold Person** is a [level 2 enchantment spell](../spells.md). It allows spellcasters to hold a target [humanoid](../../races/humanoid.md) in place. The affected creature is unable to move or act and is more susceptible to attacks.

## Description

Hold a humanoid enemy still. They can't move, act, or react. Attacks from within 3 m (10 ft) are always [Critical Hits](../../core-rules/critical-hit.md).

At the end of each turn, the affected creature can make a [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md) to end this condition.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Affects an additional target for each spell slot level above 2nd.

## Technical details

UID

`Target_HoldPerson`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Hold Person

**[Hold Person](../../conditions/hold-person-condition.md)**

Duration: 10 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity can't [Move](../../core-rules/resources.md) or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Attacks against the entity automatically succeed their [Attack Roll](../../core-rules/attacks.md).
- Attacks against the entity are always [Critical Hits](../../core-rules/critical-hit.md) if the attacker is within Range: 3 m (10 ft).
- Affected entity automatically fails all [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- At the end of each turn, the affected entity makes a [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md). On a successful save, the condition is removed.

## How to learn

Classes:

- Class level 3: [Bard](../../classes/bard.md), [Cleric](../../classes/cleric.md), [Druid](../../classes/druid.md), [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), [Wizard](../../classes/wizard.md), and [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Arctic and Forest)
- Class level 5: [Oath of Vengeance](../../classes/subclasses/oath-of-vengeance.md)
- Class level 7: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md)
- Class level 8: [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Granted by items:

- [Stillmaker](../../equipment/weapons/stillmaker.md) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 2 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Hold Person](https://bg3.wiki/wiki/Scroll_of_Hold_Person) to their spellbooks.

## Notes

- Hold Person has two incantations: *Ad Lapidē*, Latin for "To stone", and *Non Moverē*, the Latin command "Don't move!"
