---
id: cocoon
title_en: Cocoon
section: features/actions
source_url: https://bg3.wiki/wiki/Cocoon
source_revision: 446599
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
uids:
- Target_Entomb_Spider
properties:
  Cost: Action
  Details:
  - DEX Save
  - 'Melee: 1.5 m (5 ft)'
---

# Cocoon

**Cocoon** is an action gained by the [Beast Master](../../classes/subclasses/beast-master.md) ranger's [Wolf Spider Companion](wolf-spider-companion.md) at level 5. This ability allows the wolf spider to wrap enemies up in cocoons, incapacitating them for a while.

## Description

Trap a creature in your web to [Cocoon](../../conditions/cocooned.md) it.

The condition ends upon taking damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Entomb_Spider`

Spell flags

[IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Cocooned

**[Cocooned](../../conditions/cocooned.md)**

Duration: 3 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Trapped in a spider's web. Can't move (nor be moved) or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- While cocooned, the affected entity has [resistance](../../core-rules/resistances.md) to all damage and immune to all conditions within [Poisoned](../../conditions/technical/poisoned-status-group.md) group.
- Additionally, it has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) [Saving Throw](../../core-rules/saving-throws.md) and automatically fails [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- This condition ends upon taking damage or if the entity makes a successful [DC](../../core-rules/dice-rolls.md) 12 [Strength](../../core-rules/abilities/strength.md) [Saving Throw](../../core-rules/saving-throws.md)

## How to learn

Classes:

- Class level 5: [Beast Master](../../classes/subclasses/beast-master.md)

Used by creatures: [Aranea Aculeata](../../creatures/aranea-aculeata.md) and [Aranea Major](../../creatures/aranea-major.md)

## Notes

- The spellcasting ability for this creature is Dexterity.
- The Strength save is made at the start of each turn.
