---
id: shield-spell
title_en: Shield (spell)
section: spells/level-1
source_url: https://bg3.wiki/wiki/Shield_(spell)
source_revision: 425425
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Spells
- Level 1 Spells
- Abjuration spells
- Reactions
- Bugs
uids:
- Shout_Shield_Wizard
- Shout_Shield_Sorcerer
- Shout_Shield_Warlock
- Interrupt_Shield_Wizard
properties:
  Cost: Reaction + Level 1 Spell Slot
  Details: 'Range: Self'
---

# Shield (spell)

> For the mundane item, see [Shield](https://bg3.wiki/wiki/Shield_(item)). For the equipment type, see [Shields (equipment)](../../equipment/other/shields-equipment.md).

**Shield** is a [level 1 abjuration spell](../spells.md). It allows spellcasters to avoid being hit by an enemy attack at the last possible instant. It also nullifies Magic Missile damage against them.

## Description

When you are about to be hit by an enemy, use your [Reaction](../../core-rules/resources.md) to increase your [Armour Class](../../core-rules/armour-class.md) by 5. You also take no damage from [Magic Missile](magic-missile.md). These effects last until the start of your next turn.

## Properties

- **Cost**: [Reaction](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Details**: Range: Self

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UIDs

`Shout_Shield_Wizard`

Wizard version

`Shout_Shield_Sorcerer`

Sorcerer version

`Shout_Shield_Warlock`

Warlock version

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Reaction: Shield

Shield (Reaction + Level 1 Spell Slot)

When you are about to be hit by an enemy, increase your [Armour Class](../../core-rules/armour-class.md) by 5. You take no damage from [Magic Missile](magic-missile.md).

- Targets: Self
- Ask
- UID `Interrupt_Shield_Wizard`

## Condition: Shield

**[Shield](https://bg3.wiki/wiki/Shield_(condition))**

Duration: 1 turn

- Immune to Magic Missile.
- [Armour Class](../../core-rules/armour-class.md) is increased by 5.

## How to learn

Classes:

- Class level 1: [Sorcerer](../../classes/sorcerer.md), [Wizard](../../classes/wizard.md), and [The Hexblade](../../classes/subclasses/the-hexblade.md)
- Class level 3: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) and [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Granted by feats: [Magic Initiate: Sorcerer](../../features/passive/magic-initiate-sorcerer.md) and [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Granted by items:

- [Amulet of the Harpers](../../equipment/amulets/amulet-of-the-harpers.md) (Recharge: [Long rest](../../core-rules/resting.md))
- [Shield of Shielding](https://bg3.wiki/wiki/Shield_of_Shielding) (Recharge: [Long rest](../../core-rules/resting.md))
- [Elegant Studded Leather](../../equipment/armour/elegant-studded-leather.md) (Recharge: [Short rest](../../core-rules/resting.md))

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks. [Scroll of Shield](https://bg3.wiki/wiki/Scroll_of_Shield) has been entirely removed from the game.

## Notes

- This spell does not trigger [Spell Rot](https://bg3.wiki/wiki/Spell_Rot).
- If a character with more than one class using [Charisma](../../core-rules/abilities/charisma.md) as its [Spellcasting ability](../spells.md) wants this spell (e.g., [Sorcerer](../../classes/sorcerer.md) and [The Hexblade](../../classes/subclasses/the-hexblade.md)) both classes can select it.
- While the [Wizard](../../classes/wizard.md), [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) and [Eldritch Knight](../../classes/subclasses/eldritch-knight.md) classes share the same [Spellcasting ability](../spells.md) ([Intelligence](../../core-rules/abilities/intelligence.md)), this spell cannot be picked multiple times via these classes on the same character, following these rules:
  - A [Wizard](../../classes/wizard.md) selection will always be replaced by the two others as it is considered less efficient.
  - Once selected by either [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) or [Eldritch Knight](../../classes/subclasses/eldritch-knight.md), it will not be available for the other.

## Bugs

- Due to a coding error, Shield does not grant charges of [Arcane Ward](../../conditions/arcane-ward-condition.md).
- Due to an incomplete list of spell checks, Shield will not reduce the damage of Magic Missiles from [Illithid Arcanists](https://bg3.wiki/wiki/Illithid_Arcanist) for the rest of the turn *after* Shield is used as a reaction.
- When provided by an item, Shield does not provide any beneficial effects which would otherwise normally last until the start of the caster's next turn.
