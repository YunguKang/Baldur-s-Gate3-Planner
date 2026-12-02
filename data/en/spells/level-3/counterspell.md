---
id: counterspell
title_en: Counterspell
section: spells/level-3
source_url: https://bg3.wiki/wiki/Counterspell
source_revision: 444871
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Spells
- Level 3 Spells
- Abjuration spells
- Spells that gain benefits at higher levels
- Reactions
- Bugs
uids:
- Target_Counterspell
- Interrupt_Counterspell
properties:
  Cost: Reaction + Level 3 Spell Slot
---

# Counterspell

**Counterspell** is a [level 3 abjuration spell](../spells.md). It allows spellcasters to interrupt another caster's spellcasting, causing it to fail and have no effect.

## Description

Try to stop a spell being cast.

If it is higher level than the spell slot you used to Counterspell, you must make a [check](../../core-rules/abilities.md) using your spellcasting ability*[See: Bugs]* to prevent it. The check's difficulty is equal to 10 plus the level of the spell you are trying to counter.

This spell can be cast while you are [Silenced](../../conditions/silenced.md).

## Properties

- **Cost**: [Reaction](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)

## At higher levels

Counterspell can be upcast to counter spells of higher levels without requiring a check.

## Technical details

UID

`Target_Counterspell`

Spell flags

[IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Reaction: Counterspell

Counterspell (Reaction + Level 3 Spell Slot)

Stop a spell from being cast. If it is higher level than the [spell slot](../spells.md) used to Counterspell, you must roll to prevent it.

- Ask
- UID `Interrupt_Counterspell`

## How to learn

Classes:

- Class level 5: [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), and [Wizard](../../classes/wizard.md)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by items:

- [Staff of Interruption](../../equipment/weapons/staff-of-interruption.md) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks. [Scroll of Counterspell](https://bg3.wiki/wiki/Scroll_of_Counterspell) is unobtainable without third party tools.

## Notes

- Even a failed Counterspell feeds an [Abjuration School](../../classes/subclasses/abjuration-school.md) Wizard's [Arcane Ward](../../features/passive/arcane-ward.md).
- When a scroll is successfully counterspelled, the scroll is not consumed.
- Counterspell cannot be counterspelled

## Bugs

- When attempting to Counterspell a spell of higher level, the Counterspell caster's [Intelligence](../../core-rules/abilities/intelligence.md) modifier is used, instead of their spellcasting ability modifier as the tooltip states.[1]
- Arcane Ward can only be fed up to 3 charges, regardless of spell level used, due to how an additional hidden Counterspell is cast based on success or failure.

## References

1. ↑ From the definition of `TryCounterspellHigherLevel(level)` in `Mods/Shared/Scripts/thoth/helpers/CommonConditions.khn`.
