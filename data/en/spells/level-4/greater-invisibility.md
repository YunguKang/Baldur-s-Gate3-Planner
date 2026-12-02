---
id: greater-invisibility
title_en: Greater Invisibility
section: spells/level-4
source_url: https://bg3.wiki/wiki/Greater_Invisibility
source_revision: 387810
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Illusion spells
- Spells that can be transcribed
- Actions
uids:
- Target_Invisibility_Greater
properties:
  Cost: Action + Level 4 Spell Slot
  Details:
  - 'Range: 1.5 m (5 ft)'
  - Concentration
---

# Greater Invisibility

**Greater Invisibility** is a [level 4 illusion spell](../spells.md). It allows spellcasters to provide a more resilient form of [Invisibility](../level-2/invisibility-spell.md) for their allies.

## Description

Turn a creature Invisible. Attacks against it have [Disadvantage](../../core-rules/advantage.md). It attacks with [Advantage](../../core-rules/advantage.md).

Invisibility breaks when you fail increasingly harder [Stealth](../../core-rules/skills/stealth.md) [Checks](../../core-rules/abilities.md) on attacking, casting spells, or interacting with items.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 4 Spell Slot](../spells.md)
- **Details**
  - Range: 1.5 m (5 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Invisibility_Greater`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Greater Invisibility

**[Greater Invisibility](../../conditions/greater-invisibility-condition.md)**

Duration: 10 turns

- Entity has [Advantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Attack Rolls against it have [Disadvantage](../../core-rules/advantage.md)
- When interacting with items, casting spells, or attacking, the entity needs to succeed on a [Stealth](../../core-rules/skills/stealth.md) [Check](../../core-rules/abilities.md) to maintain Invisibility. The Check becomes harder with each successful attempt.

## How to learn

Classes:

- Class level 7: [Bard](../../classes/bard.md), [Sorcerer](../../classes/sorcerer.md), [Wizard](../../classes/wizard.md), [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Underdark), [The Archfey](../../classes/subclasses/the-archfey.md), and [The Hexblade](../../classes/subclasses/the-hexblade.md)

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 4 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Greater Invisibility](https://bg3.wiki/wiki/Scroll_of_Greater_Invisibility) to their spellbooks.

## Notes

- The [Stealth](../../core-rules/skills/stealth.md) check [Difficulty Class](../../core-rules/dice-rolls.md) for this spell starts at 15 and increases with the number of successes, with the exact scaling determined by difficulty:
  - Outside of [Honour](../../core-rules/difficulty.md) mode, the DC scales *linearly*: DC=15+(number of previous successful Stealth checks)
  - In Honour mode, the DC scales *quadratically*: DC=15+(number of previous successful Stealth checks)2
- Actions with the [Invisible](https://bg3.wiki/wiki/Invisible_(spell_flag)) flag can be performed without this Stealth check. They also do not increase the Stealth check DC of subsequent actions.
- A hidden character who is out of combat can cast this spell on allies in combat without expending their action in this combat. While casting the spell is likely to render the caster unstealthed and add them into the initiative order, the caster still has their action in combat.[*verify*]
