---
id: hold-monster
title_en: Hold Monster
section: spells/level-5
source_url: https://bg3.wiki/wiki/Hold_Monster
source_revision: 393908
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Wisdom saving throws
- Actions
- Bugs
uids:
- Target_HoldMonster
properties:
  Cost: Action + Level 5 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Hold Monster

**Hold Monster** is a [level 5 enchantment spell](../spells.md). It allows spellcasters to Paralyse a creature, preventing them from acting and making them vulnerable to attacks.

## Description

[Paralyse](../../conditions/hold-monster-condition.md) a creature. It can't [move](../../core-rules/resources.md), [act](../../core-rules/resources.md), or [react](../../core-rules/reactions.md). Attacks from within 3 m (10 ft) are always [critical hits](../../core-rules/critical-hit.md).

No effect on undead.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 5 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Affects an additional target for each spell slot level above 5th.

## Technical details

UID

`Target_HoldMonster`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Hold Monster

**[Hold Monster](../../conditions/hold-monster-condition.md)**

Duration: 10 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity can't [Move](../../core-rules/resources.md) or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Attacks against the entity have [Advantage](../../core-rules/advantage.md).
- Attacks against the entity are always [Critical Hits](../../core-rules/critical-hit.md) if the attacker is within 3 m (10 ft).
- Affected entity automatically fails all [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- At the end of each turn, the affected entity makes a [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md). On a successful save, the condition is removed.

## How to learn

Classes:

- Class level 9: [Bard](../../classes/bard.md), [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), [Wizard](../../classes/wizard.md), and [War Domain](../../classes/subclasses/war-domain.md) (Domain Spell)

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 5 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Hold Monster](../../items/consumables/scroll-of-hold-monster.md) to their spellbooks.

## Bugs

- Upcast versions of this spell gain the ability to target multiple creatures, but as the spell lacks the SpellFlag `IgnorePreviouslyPickedEntities` the same creature can be selected multiple times, requiring a saving throw for each time they are selected.
