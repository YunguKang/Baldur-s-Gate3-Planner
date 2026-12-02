---
id: sleep
title_en: Sleep
section: spells/level-1
source_url: https://bg3.wiki/wiki/Sleep
source_revision: 433002
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
uids:
- Target_Sleep
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Targets: Creatures with cumulative HP less than 24'
---

# Sleep

**Sleep** is a [level 1 enchantment spell](../spells.md). It allows the spellcaster to temporarily make conscious creatures fall into a deep slumber.

## Description

Put creatures into a magical slumber. Select targets up to a combined 24 [Hit Points](../../core-rules/hit-points.md).

The condition ends upon taking damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Details**
  - Range: 18 m (60 ft)
  - Targets: Creatures with cumulative HP less than 24

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Affect creatures with more hit points at higher levels. The total hit points of creatures this spell can affect is increased by 8 hit points per level.

## Technical details

UID

`Target_Sleep`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Sleeping

**[Sleeping](../../conditions/sleeping.md)**

Duration: 2 turns

- A sleeping creature cannot move or act.
- Moreover, the creature automatically fails [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md), and any attack that hits the creature is a [critical hit](../../core-rules/critical-hit.md) if the attacker is within 1.5 m (5 ft) of the creature.
- Removed by taking damage, becoming [Wet](../../conditions/wet.md), receiving [Help](../../features/actions/help.md) or being [Shoved](../../features/actions/shove.md).

## How to learn

Classes:

- Class level 1: [Bard](../../classes/bard.md), [Sorcerer](../../classes/sorcerer.md), [Wizard](../../classes/wizard.md), [Knowledge Domain](../../classes/subclasses/knowledge-domain.md) (Domain Spell), [The Archfey](../../classes/subclasses/the-archfey.md), and [Draconic Bloodline](../../classes/subclasses/draconic-bloodline.md) (Brass/Fire Ancestry)
- Class level 3: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) and [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Granted by features:

- [Magic Initiate: Bard](../../features/passive/magic-initiate-bard.md)
- [Magic Initiate: Sorcerer](../../features/passive/magic-initiate-sorcerer.md)
- [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Other ways to learn:

- [Wizards](../../classes/wizard.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Sleep](https://bg3.wiki/wiki/Scroll_of_Sleep) to their spellbooks.

## Notes

- This spell cannot be used against [Undead](../../races/undead.md) or creatures immune to magical sleep. Magical sleep immunity is most commonly seen among races with [Fey Ancestry](../../features/passive/fey-ancestry.md). For those not born with this immunity, an [Elixir of Peerless Focus](../../items/consumables/elixir-of-peerless-focus.md) grants the same benefit.
- This spell cannot be used against any creature already affected by [Unconscious](../../conditions/technical/unconscious-status-group.md).
