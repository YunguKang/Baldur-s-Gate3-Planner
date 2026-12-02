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

**Expeditious Retreat** is a [level 1 transmutation spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to move more swiftly.

## Description

Gain [Dash](https://bg3.wiki/wiki/Dash_(condition)) immediately and as a bonus action on each of your turns until this spell ends.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - Range: Self
  - [Concentration](https://bg3.wiki/wiki/Concentration)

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

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- [Dash](https://bg3.wiki/wiki/Dash) available as a [Bonus Action](https://bg3.wiki/wiki/Bonus_Action).

## How to learn

Classes:

- Class level 1: [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Warlock](https://bg3.wiki/wiki/Warlock), and [Wizard](https://bg3.wiki/wiki/Wizard)
- Class level 3: [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster) and [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight)

Granted by features:

- [Magic Initiate: Sorcerer](https://bg3.wiki/wiki/Magic_Initiate:_Sorcerer)
- [Magic Initiate: Warlock](https://bg3.wiki/wiki/Magic_Initiate:_Warlock)
- [Magic Initiate: Wizard](https://bg3.wiki/wiki/Magic_Initiate:_Wizard)

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Expeditious Retreat](https://bg3.wiki/wiki/Scroll_of_Expeditious_Retreat) to their spellbooks.

## Bugs

- Expeditious Retreat lacks the second-level of Dash-stacking functionality found on other Dash abilities.
- Despite applying [Dash](https://bg3.wiki/wiki/Dash_(condition)) immediately, casting Expeditious Retreat will not trigger passives found on [Linebreaker Boots](https://bg3.wiki/wiki/Linebreaker_Boots), [The Speedy Lightfeet](https://bg3.wiki/wiki/The_Speedy_Lightfeet), [Fleetfingers](https://bg3.wiki/wiki/Fleetfingers), [Springstep Boots](https://bg3.wiki/wiki/Springstep_Boots), and [Boots of Arcane Bolstering](https://bg3.wiki/wiki/Boots_of_Arcane_Bolstering). These passives are only triggered by actions with a specific `SpellCategory`.
  - The subsequently granted [Dash (bonus action)](https://bg3.wiki/wiki/Dash_(bonus_action)) correctly triggers these passives.
