---
id: phantasmal-force
title_en: Phantasmal Force
section: spells/level-2
source_url: https://bg3.wiki/wiki/Phantasmal_Force
source_revision: 404047
source_lastmod: '2026-11-28T13:23:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Illusion spells
- Intelligence saving throws
- Actions
uids:
- Target_PhantasmalForce
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - INT Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Phantasmal Force

**Phantasmal Force** is a [level 2 illusion spell](../spells.md). It allows spellcasters to flood a target creature's mind with an illusion of the last thing that attacked it, dealing 1d6 [Psychic](../../core-rules/damage-types/psychic.md) damage per turn, changing to the last type of damage inflicted upon the target.

## Description

Deal damage to a creature each turn. At the start of its turn, it takes [Psychic](../../core-rules/damage-types/psychic.md) damage. Each subsequent time it takes damage, the damage type of Phantasmal Force changes to match that damage type.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Details**
  - [INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_PhantasmalForce`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Phantasmal Force

**[Phantasmal Force](https://bg3.wiki/wiki/Phantasmal_Force_(condition))**

Duration: 10 turns

[INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

Haunted by an echo of the last thing that attacked them.

- Takes 1d6 [Psychic](../../core-rules/damage-types/psychic.md) damage each turn.
- When the target takes damage from another source, Phantasmal Force changes to that damage type.
- At the end of each turn, the target makes an [Intelligence](../../core-rules/abilities/intelligence.md) [Saving Throw](../../core-rules/saving-throws.md). On a success, the condition ends.

## How to learn

Classes:

- Class level 3: [Bard](../../classes/bard.md), [Sorcerer](../../classes/sorcerer.md), [Wizard](../../classes/wizard.md), [The Great Old One](../../classes/subclasses/the-great-old-one.md), and [The Archfey](../../classes/subclasses/the-archfey.md)
- Class level 7: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md)
- Class level 8: [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks. [Scroll of Phantasmal Force](https://bg3.wiki/wiki/Scroll_of_Phantasmal_Force) is unobtainable without third party tools.

## Notes

- The individual Phantasmal Force damage conditions all share the same `StackID` with each other, meaning only one may be active on a character at a time. Due to the way the passive is written, this causes a priority effect where the conditions follow this order of priority (with the earlier conditions taking priority over later conditions):
  - Slashing > Piercing > Bludgeoning > Acid > Thunder > Necrotic > Fire > Lightning > Cold > Psychic > Poison > Radiant > Force
    - For example, if a character casts [Ice Knife](../level-1/ice-knife.md), which deals both Piercing and Cold damage, on a target that is affected by Phantasmal Force, the enemy will be left with Phantasmal Force: Piercing.
