---
id: expeditious-retreat
title_en: Expeditious Retreat
section: spells/level-1
source_url: https://bg3.wiki/wiki/Expeditious_Retreat
source_revision: 407220
source_lastmod: '2026-11-28T13:21:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Transmutation spells
- Spells that can be transcribed
- Bonus actions
- Bugs
uids:
- Shout_ExpeditiousRetreat
properties:
  Cost: Bonus Action + Level 1 Spell Slot
  Details:
  - 'Range: Self'
  - Concentration
---

# Expeditious Retreat

**Expeditious Retreat** is a [level 1 transmutation spell](../spells.md). It allows spellcasters to move more swiftly.

## Description

Gain [Dash](https://bg3.wiki/wiki/Dash_(condition)) immediately and as a bonus action on each of your turns until this spell ends.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Details**
  - Range: Self
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_ExpeditiousRetreat`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Grants:

- [Dash (bonus action)](https://bg3.wiki/wiki/Dash_(bonus_action))

## Condition: Expeditious Retreat

**[Expeditious Retreat](https://bg3.wiki/wiki/Expeditious_Retreat_(condition))**

Duration: Until [long rest](../../core-rules/resting.md)

- [Dash](../../features/actions/dash.md) available as a [Bonus Action](../../core-rules/resources.md).

## How to learn

Classes:

- Class level 1: [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), and [Wizard](../../classes/wizard.md)
- Class level 3: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) and [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Granted by features:

- [Magic Initiate: Sorcerer](../../features/passive/magic-initiate-sorcerer.md)
- [Magic Initiate: Warlock](../../features/passive/magic-initiate-warlock.md)
- [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Other ways to learn:

- [Wizards](../../classes/wizard.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Expeditious Retreat](https://bg3.wiki/wiki/Scroll_of_Expeditious_Retreat) to their spellbooks.

## Bugs

- Expeditious Retreat lacks the second-level of Dash-stacking functionality found on other Dash abilities.
- Despite applying [Dash](https://bg3.wiki/wiki/Dash_(condition)) immediately, casting Expeditious Retreat will not trigger passives found on [Linebreaker Boots](../../equipment/footwear/linebreaker-boots.md), [The Speedy Lightfeet](../../equipment/footwear/the-speedy-lightfeet.md), [Fleetfingers](https://bg3.wiki/wiki/Fleetfingers), [Springstep Boots](../../equipment/footwear/springstep-boots.md), and [Boots of Arcane Bolstering](../../equipment/footwear/boots-of-arcane-bolstering.md). These passives are only triggered by actions with a specific `SpellCategory`.
  - The subsequently granted [Dash (bonus action)](https://bg3.wiki/wiki/Dash_(bonus_action)) correctly triggers these passives.
