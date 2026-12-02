---
id: invisibility-spell
title_en: Invisibility (spell)
section: spells/level-2
source_url: https://bg3.wiki/wiki/Invisibility_(spell)
source_revision: 445143
source_lastmod: '2026-11-28T13:21:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Illusion spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
uids:
- Target_Invisibility
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# Invisibility (spell)

> See also: [Invisibility (disambiguation)](../../disambiguation/invisibility-disambiguation.md)

**Invisibility** is a [level 2 illusion spell](../spells.md). It allows spellcasters to turn themselves and other creatures [Invisible](../../conditions/invisible.md) to the naked eye.

## Description

Touch a creature to turn it [Invisible](../../conditions/invisible.md). Attacks against it have [Disadvantage](../../core-rules/advantage.md). It attacks with [Advantage](../../core-rules/advantage.md).

[Invisibility](../../conditions/invisible.md) ends early if the invisible entity attacks, casts another spell, interacts with an object, takes an action or bonus action, or is damaged.*[See Notes]*

Condition ends early if the creature attacks or casts a spell.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Details**
  - Melee: 1.5 m (5 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Affects an additional target for each spell slot level above 2nd.

## Technical details

UID

`Target_Invisibility`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), UnavailableInDialogs

## Condition: Invisible

**[Invisible](../../conditions/invisible.md)**

Duration: 10 turns

- Has [Advantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and imposes [Disadvantage](../../core-rules/advantage.md) on enemy Attack Rolls.

Invisibility ends early if the invisible entity attacks, casts another spell, interacts with an object, takes an action or bonus action, or is damaged.

## How to learn

Classes:

- Class level 3: [Bard](../../classes/bard.md), [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), [Wizard](../../classes/wizard.md), and [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Grassland)
- Class level 7: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md)
- Class level 8: [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Granted by items:

- [Shifting Corpus Ring](../../equipment/rings/shifting-corpus-ring.md) (Recharge: [Long rest](../../core-rules/resting.md))
- [Fetish of Callarduran Smoothhands](../../equipment/rings/fetish-of-callarduran-smoothhands.md) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 2 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Invisibility](https://bg3.wiki/wiki/Scroll_of_Invisibility) to their spellbooks.

## Notes

- Actions with the [Invisible](https://bg3.wiki/wiki/Invisible_(spell_flag)) spell flag can be safely performed without breaking invisibility. These include:
  - Many movement actions, such as [Dash](../../features/actions/dash.md) and [Jump](../../features/actions/jump.md).
  - Using certain items, including potions.
  - Opening most containers without adding or removing anything.
  - Casting certain spells such as [Minor Illusion](../level-0/minor-illusion.md).
- Becoming [Wet](../../conditions/wet.md) breaks invisibility.
- [Duergar](../../races/dwarf.md) acquire a [cantrip](../level-0/invisibility-duergar.md) version of this spell at character level 5.
- Invisibility has two incantations: **Evanesco**, Latin for *"I disappear/vanish"*, and **Invisiblis**, Latin for *"Invisibility"*.
