---
id: minor-illusion
title_en: Minor Illusion
section: spells/level-0
source_url: https://bg3.wiki/wiki/Minor_Illusion
source_revision: 439916
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Illusion spells
- Actions
- Summoning actions
- Spells that can be cast while silenced
uids:
- Target_MinorIllusion
properties:
  Cost: Action
  Details: 'Range: 18 m (60 ft)'
---

# Minor Illusion

**Minor Illusion** is a [cantrip (Illusion)](../spells.md). It conjures a [simple illusion](https://bg3.wiki/wiki/Cat_(Minor_Illusion)) to distract and / or lure creatures.

## Description

Create an illusion that compels nearby creatures to investigate.

You can remain hidden while casting this spell.

This spell can be cast while you are [Silenced](../../conditions/silenced.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**: Range: 18 m (60 ft)

## Technical details

UID

`Target_MinorIllusion`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IgnoreSilence](https://bg3.wiki/wiki/IgnoreSilence_(spell_flag)), [Invisible](https://bg3.wiki/wiki/Invisible_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [Stealth](https://bg3.wiki/wiki/Stealth_(spell_flag))

## Creature: Cat (Minor Illusion)

| [STR](../../core-rules/abilities/strength.md) **0** (-5) | [DEX](../../core-rules/abilities/dexterity.md) **0** (-5) | [CON](../../core-rules/abilities/constitution.md) **0** (-5) | [INT](../../core-rules/abilities/intelligence.md) **0** (-5) | [WIS](../../core-rules/abilities/wisdom.md) **0** (-5) | [CHA](../../core-rules/abilities/charisma.md) **0** (-5) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | 10 turns | 10 turns | 10 turns |
| Hit Points | Hit Points | Hit Points | 1 | 1 | 1 |
| Armour Class | Armour Class | Armour Class | 10 | 10 | 10 |
| Movement Speed | Movement Speed | Movement Speed | 0 m (0 ft) | 0 m (0 ft) | 0 m (0 ft) |

## How to learn

Classes:

- Class level 1: [Bard](../../classes/bard.md), [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), and [Wizard](../../classes/wizard.md)
- Class level 3: [Eldritch Knight](../../classes/subclasses/eldritch-knight.md), [Arcane Trickster](../../classes/subclasses/arcane-trickster.md), and [Way of Shadow](../../classes/subclasses/way-of-shadow.md)

Races:

- Character level 1: [High Elf](../../races/elf.md) and [High Half-Elf](../../races/half-elf.md)

(*Character level* is the sum of all class levels for a multi-classed character.)

Granted by feats: [Magic Initiate: Bard](../../features/passive/magic-initiate-bard.md), [Magic Initiate: Sorcerer](../../features/passive/magic-initiate-sorcerer.md), [Magic Initiate: Warlock](../../features/passive/magic-initiate-warlock.md), and [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks.

## Notes

- This cantrip does not require [concentration](../../core-rules/concentration.md).
- It does not break [Invisibility](../../conditions/invisible.md).
- It has significant utility throughout the entire game:
  - It lasts 10 turns when not successfully investigated.
  - [Illusion School](../../classes/subclasses/illusion-school.md) Wizards can cast [Improved Minor Illusion](improved-minor-illusion.md) as a [Bonus Action](../../core-rules/resources.md) that lasts 20 turns instead.
  - When NPCs successfully "investigate" the illusion, it will disappear.
    - *Outside* of combat, this cantrip causes most NPCs to walk towards the illusion and surround it. There is no actual investigation skill check involved, but they will automatically succeed in "investigation" after ~1 turn not including walking time. This can be particularly deadly as a preparation for a first-strike ambush (e.g., luring a number of potential targets into a small area, then hitting them with a [Fireball](../level-3/fireball.md)).
    - *During* combat, it causes enemies to turn towards the illusion regardless of investigation check. Enemies must succeed a fixed DC 15 investigation check in order to successfully investigate the illusion. If enemies fail, the illusion will remain, and enemies may potentially also walk towards and even attack the illusion if the target prioritization permits.
  - The illusion activates [traps](../../core-rules/trap.md) if placed on top of them.
  - If placed on top of a vent, the illusion prevents gas from coming out, just as if a physical item were placed there.
- If cast again before an existing version ends, observers will not move to investigate the new one.
