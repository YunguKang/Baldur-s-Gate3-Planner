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

> For the mundane item, see [Shield](https://bg3.wiki/wiki/Shield_(item)). For the equipment type, see [Shields (equipment)](https://bg3.wiki/wiki/Shields_(equipment)).

**Shield** is a [level 1 abjuration spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to avoid being hit by an enemy attack at the last possible instant. It also nullifies Magic Missile damage against them.

## Description

When you are about to be hit by an enemy, use your [Reaction](https://bg3.wiki/wiki/Reaction) to increase your [Armour Class](https://bg3.wiki/wiki/Armour_Class) by 5. You also take no damage from [Magic Missile](https://bg3.wiki/wiki/Magic_Missile). These effects last until the start of your next turn.

## Properties

- **Cost**: [Reaction](https://bg3.wiki/wiki/Resources#Reaction) + [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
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

When you are about to be hit by an enemy, increase your [Armour Class](https://bg3.wiki/wiki/Armour_Class) by 5. You take no damage from [Magic Missile](https://bg3.wiki/wiki/Magic_Missile).

- Targets: Self
- Ask
- UID `Interrupt_Shield_Wizard`

## Condition: Shield

**[Shield](https://bg3.wiki/wiki/Shield_(condition))**

Duration: 1 turn

- Immune to Magic Missile.
- [Armour Class](https://bg3.wiki/wiki/Armour_Class) is increased by 5.

## How to learn

Classes:

- Class level 1: [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Wizard](https://bg3.wiki/wiki/Wizard), and [The Hexblade](https://bg3.wiki/wiki/The_Hexblade)
- Class level 3: [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster) and [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight)

Granted by feats: [Magic Initiate: Sorcerer](https://bg3.wiki/wiki/Magic_Initiate:_Sorcerer) and [Magic Initiate: Wizard](https://bg3.wiki/wiki/Magic_Initiate:_Wizard)

Granted by items:

- [Amulet of the Harpers](https://bg3.wiki/wiki/Amulet_of_the_Harpers) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))
- [Shield of Shielding](https://bg3.wiki/wiki/Shield_of_Shielding) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))
- [Elegant Studded Leather](https://bg3.wiki/wiki/Elegant_Studded_Leather) (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest))

Other ways to learn:

- There are no scrolls available for [wizards](https://bg3.wiki/wiki/Wizard) to [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) to their spellbooks. [Scroll of Shield](https://bg3.wiki/wiki/Scroll_of_Shield) has been entirely removed from the game.

## Notes

- This spell does not trigger [Spell Rot](https://bg3.wiki/wiki/Spell_Rot).
- If a character with more than one class using [Charisma](https://bg3.wiki/wiki/Charisma) as its [Spellcasting ability](https://bg3.wiki/wiki/Spellcasting_ability) wants this spell (e.g., [Sorcerer](https://bg3.wiki/wiki/Sorcerer) and [The Hexblade](https://bg3.wiki/wiki/The_Hexblade)) both classes can select it.
- While the [Wizard](https://bg3.wiki/wiki/Wizard), [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster) and [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight) classes share the same [Spellcasting ability](https://bg3.wiki/wiki/Spellcasting_ability) ([Intelligence](https://bg3.wiki/wiki/Intelligence)), this spell cannot be picked multiple times via these classes on the same character, following these rules:
  - A [Wizard](https://bg3.wiki/wiki/Wizard) selection will always be replaced by the two others as it is considered less efficient.
  - Once selected by either [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster) or [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight), it will not be available for the other.

## Bugs

- Due to a coding error, Shield does not grant charges of [Arcane Ward](https://bg3.wiki/wiki/Arcane_Ward_(condition)).
- Due to an incomplete list of spell checks, Shield will not reduce the damage of Magic Missiles from [Illithid Arcanists](https://bg3.wiki/wiki/Illithid_Arcanist) for the rest of the turn *after* Shield is used as a reaction.
- When provided by an item, Shield does not provide any beneficial effects which would otherwise normally last until the start of the caster's next turn.
