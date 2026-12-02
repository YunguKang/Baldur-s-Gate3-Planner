---
id: dimension-door
title_en: Dimension Door
section: spells/level-4
source_url: https://bg3.wiki/wiki/Dimension_Door
source_revision: 448300
source_lastmod: '2026-11-30T07:14:42Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Conjuration spells
- Spells that can be transcribed
- Actions
- Teleportation actions
uids:
- Teleportation_DimensionDoor
properties:
  Cost: Action + Level 4 Spell Slot
  Details:
  - 'Range: 30 m (100 ft)'
  - 'Targets: 1 moveable ally, Medium or smaller'
---

# Dimension Door

**Dimension Door** is a [level 4 conjuration spell](../spells.md). It teleports the caster and an ally.

## Description

Teleport yourself and up to one adjacent ally to a place you can see. The ally cannot be larger than [Medium](https://bg3.wiki/wiki/Creature_Size).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 4 Spell Slot](../spells.md)
- **Details**
  - Range: 30 m (100 ft)
  - Targets: 1 moveable ally, [Medium](../../core-rules/creature-size.md) or smaller

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Teleportation_DimensionDoor`

Spell flags

CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Classes:

- Class level 7: [Bard](../../classes/bard.md), [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), [Wizard](../../classes/wizard.md), and [Trickery Domain](../../classes/subclasses/trickery-domain.md) (Domain Spell)

Granted by items:

- [Spaceshunt Boots](../../equipment/footwear/spaceshunt-boots.md) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 4 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Dimension Door](https://bg3.wiki/wiki/Scroll_of_Dimension_Door) to their spellbooks.

## Notes

- The allied creature must be within 2 m (7 ft) of the caster.
- The caster can select themselves as the *allied creature*. This teleports them alone at the cost of an [Action](../../core-rules/resources.md), equivalent to an [Arrow of Transposition](https://bg3.wiki/wiki/Arrow_of_Transposition).
- This spell cannot teleport allies who are immobile or immune to forced movement, such as from [Steadfast](../../features/passive/steadfast.md) from the [Helldusk Boots](../../equipment/footwear/helldusk-boots.md). Attempting to target such a character displays the message: "This character cannot be moved by force".
  - In Explorer difficulty, non-party allies and summons receive a buff that makes them immune to being shoved. This consequently makes them impossible to target with Dimension Door as well.
