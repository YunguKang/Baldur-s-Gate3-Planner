---
id: hypnotic-pattern
title_en: Hypnotic Pattern
section: spells/level-3
source_url: https://bg3.wiki/wiki/Hypnotic_Pattern
source_revision: 419639
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Illusion spells
- Spells that can be transcribed
- Wisdom saving throws
- Actions
- Spells that can be cast while silenced
uids:
- Target_HypnoticPattern
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - 'AoE: 9 m (30 ft) Radius'
  - Concentration
---

# Hypnotic Pattern

**Hypnotic Pattern** is a [level 3 illusion spell](../spells.md). It allows spellcasters to hypnotise all creatures within an area.

## Description

[Hypnotise](https://bg3.wiki/wiki/Hypnotised) creatures that can see the pattern. They cannot attack you. They cannot move nor act.

This spell can be cast while you are [Silenced](../../conditions/silenced.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - AoE: 9 m (30 ft) Radius
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_HypnoticPattern`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Hypnotised

**[Hypnotised](https://bg3.wiki/wiki/Hypnotised)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't [Move](../../core-rules/resources.md) or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Removed by taking damage, being [Shoved](../../features/actions/shove.md), or [Helped](../../features/actions/help.md).

## How to learn

Classes:

- Class level 5: [Bard](../../classes/bard.md), [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), [Wizard](../../classes/wizard.md), and [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Desert)

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 3 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Hypnotic Pattern](https://bg3.wiki/wiki/Scroll_of_Hypnotic_Pattern) to their spellbooks.

## Notes

- [Undead](../../races/undead.md) creatures (except [Zombies](https://bg3.wiki/wiki/Zombie_(Animate_Dead))), as well as [Constructs](../../creatures/construct.md) and [Doppelgangers](https://bg3.wiki/wiki/Doppelganger_(creature)), are immune to Hypnotic Pattern.[*verify*]
- If a companion is hit by the player character's use of the spell, they incur a -10 [approval](../../core-rules/approval.md) upon being released.
- The caster and its allies will be hit by this spell if in range. To avoid this, the caster may use [Metamagic: Careful Spell](../../features/passive/metamagic-careful-spell.md).
