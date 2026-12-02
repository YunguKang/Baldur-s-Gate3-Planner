---
id: charm-person
title_en: Charm Person
section: spells/level-1
source_url: https://bg3.wiki/wiki/Charm_Person
source_revision: 327980
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Wisdom saving throws
- Actions
uids:
- Target_CharmPerson
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
---

# Charm Person

**Charm Person** is a [level 1 enchantment spell](../spells.md). It allows spellcasters to temporarily charm a humanoid creature, granting Advantage on Charisma Checks.

## Description

Charm a [humanoid](../../lists/list-of-creature-types.md) to prevent it from attacking you. You gain [Advantage](../../core-rules/advantage.md) on [Charisma](../../core-rules/abilities/charisma.md) [Checks](../../core-rules/abilities.md) in dialogue.

Enemies have [Advantage](../../core-rules/advantage.md) on [Saving Throws](../../core-rules/saving-throws.md) against being [Charmed](../../conditions/charmed.md).

Condition ends early if you or an ally hurts the target.

In higher difficulty modes, the target might accuse you of enchanting them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Affect an additional target for each spell slot level above 1st.

## Technical details

UID

`Target_CharmPerson`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Charmed

**[Charmed](../../conditions/charmed.md)**

Duration: 10 turns

- Cannot attack the spellcaster. The spellcaster has [Advantage](../../core-rules/advantage.md) on [Charisma](../../core-rules/abilities/charisma.md) [Checks](../../core-rules/abilities.md) in dialogue.

## How to learn

Classes:

- Class level 1: [Bard](../../classes/bard.md), [Druid](../../classes/druid.md), [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), [Wizard](../../classes/wizard.md), and [Trickery Domain](../../classes/subclasses/trickery-domain.md) (Domain Spell)
- Class level 3: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) and [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Granted by features:

- [Magic Initiate: Bard](../../features/passive/magic-initiate-bard.md)
- [Magic Initiate: Druid](../../features/passive/magic-initiate-druid.md)
- [Magic Initiate: Sorcerer](../../features/passive/magic-initiate-sorcerer.md)
- [Magic Initiate: Warlock](../../features/passive/magic-initiate-warlock.md)
- [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Granted by items:

- [Shar's Temptation](../../equipment/amulets/shars-temptation.md)

Other ways to learn:

- [Wizards](../../classes/wizard.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Charm Person](https://bg3.wiki/wiki/Scroll_of_Charm_Person) to their spellbooks.
