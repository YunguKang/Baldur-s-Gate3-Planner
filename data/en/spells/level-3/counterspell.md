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

**Counterspell** is a [level 3 abjuration spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to interrupt another caster's spellcasting, causing it to fail and have no effect.

## Description

Try to stop a spell being cast.

If it is higher level than the spell slot you used to Counterspell, you must make a [check](https://bg3.wiki/wiki/Ability_Check) using your spellcasting ability*[See: Bugs]* to prevent it. The check's difficulty is equal to 10 plus the level of the spell you are trying to counter.

This spell can be cast while you are [Silenced](https://bg3.wiki/wiki/Silenced).

## Properties

- **Cost**: [Reaction](https://bg3.wiki/wiki/Resources#Reaction) + [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)

## At higher levels

Counterspell can be upcast to counter spells of higher levels without requiring a check.

## Technical details

UID

`Target_Counterspell`

Spell flags

[IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Reaction: Counterspell

Counterspell (Reaction + Level 3 Spell Slot)

Stop a spell from being cast. If it is higher level than the [spell slot](https://bg3.wiki/wiki/Spell_slot) used to Counterspell, you must roll to prevent it.

- Ask
- UID `Interrupt_Counterspell`

## How to learn

Classes:

- Class level 5: [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Warlock](https://bg3.wiki/wiki/Warlock), and [Wizard](https://bg3.wiki/wiki/Wizard)
- Class level 6: [College of Lore](https://bg3.wiki/wiki/College_of_Lore) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

Granted by items:

- [Staff of Interruption](https://bg3.wiki/wiki/Staff_of_Interruption) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))

Other ways to learn:

- There are no scrolls available for [wizards](https://bg3.wiki/wiki/Wizard) to [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) to their spellbooks. [Scroll of Counterspell](https://bg3.wiki/wiki/Scroll_of_Counterspell) is unobtainable without third party tools.

## Notes

- Even a failed Counterspell feeds an [Abjuration School](https://bg3.wiki/wiki/Abjuration_School) Wizard's [Arcane Ward](https://bg3.wiki/wiki/Arcane_Ward).
- When a scroll is successfully counterspelled, the scroll is not consumed.
- Counterspell cannot be counterspelled

## Bugs

- When attempting to Counterspell a spell of higher level, the Counterspell caster's [Intelligence](https://bg3.wiki/wiki/Intelligence) modifier is used, instead of their spellcasting ability modifier as the tooltip states.[1]
- Arcane Ward can only be fed up to 3 charges, regardless of spell level used, due to how an additional hidden Counterspell is cast based on success or failure.

## References

1. ↑ From the definition of `TryCounterspellHigherLevel(level)` in `Mods/Shared/Scripts/thoth/helpers/CommonConditions.khn`.
