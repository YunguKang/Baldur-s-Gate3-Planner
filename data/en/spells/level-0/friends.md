---
id: friends
title_en: Friends
section: spells/level-0
source_url: https://bg3.wiki/wiki/Friends
source_revision: 418713
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Enchantment spells
- Actions
- Spells that can be cast while silenced
uids:
- Target_Friends
properties:
  Cost: Action
  Details:
  - 'Range: 9 m (30 ft)'
  - Concentration
---

# Friends

**Friends** is a [cantrip (Enchantment)](../spells.md). It makes the caster appear more charismatic to the affected creature.

## Description

Gain [Advantage](../../core-rules/advantage.md) on [Charisma](../../core-rules/abilities/charisma.md) [Checks](../../core-rules/abilities.md) against a non-[hostile](https://bg3.wiki/wiki/Hostile) creature.

This spell can be cast while you are [Silenced](../../conditions/silenced.md).

In higher difficulty modes, the target might accuse you of enchanting them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: 9 m (30 ft)
  - [Concentration](../../core-rules/concentration.md)

## Technical details

UID

`Target_Friends`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Friends

**[Friends](https://bg3.wiki/wiki/Friends_(condition))**

Duration: 10 turns

- Has [Advantage](../../core-rules/advantage.md) on [Charisma](../../core-rules/abilities/charisma.md) [Checks](../../core-rules/abilities.md) directed at the target creature.

In higher difficulty modes, the target might accuse you of enchanting them.

## How to learn

Classes:

- Class level 1: [Bard](../../classes/bard.md), [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), and [Wizard](../../classes/wizard.md)
- Class level 3: [Eldritch Knight](../../classes/subclasses/eldritch-knight.md) and [Arcane Trickster](../../classes/subclasses/arcane-trickster.md)

Races:

- Character level 1: [High Elf](../../races/elf.md) and [High Half-Elf](../../races/half-elf.md)

(*Character level* is the sum of all class levels for a multi-classed character.)

Granted by feats: [Magic Initiate: Bard](../../features/passive/magic-initiate-bard.md), [Magic Initiate: Sorcerer](../../features/passive/magic-initiate-sorcerer.md), [Magic Initiate: Warlock](../../features/passive/magic-initiate-warlock.md), and [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks.

## Notes

- If cast on companions, they lose 10 [approval](../../core-rules/approval.md) when the effect ends, regardless of difficulty. On Tactician and above difficulty, casting the cantrip on someone is considered a crime. Some targets may immediately become [hostile](https://bg3.wiki/wiki/Hostile) if they see the caster upon the effect expiring.
  - If using custom difficulty, this behaviour is specifically tied to the **Additional Combat Mechanics** option.
- [Split Enchantment](../../features/passive/split-enchantment.md), the level 10 feature of [Enchantment School](../../classes/subclasses/enchantment-school.md) Wizards, breaks the casting of this cantrip in dialogue dice rolling, and does not result in the roll being made with advantage.
