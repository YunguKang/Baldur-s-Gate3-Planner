---
id: open-wounds
title_en: Open Wounds
section: features/actions
source_url: https://bg3.wiki/wiki/Open_Wounds
source_revision: 295283
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Class actions
- Dexterity saving throws
- Actions
- Sources of Piercing damage
uids:
- Target_OpenWounds_Redcap
- Target_LOW_BlushingMermaid_Redcap_OpenWounds
properties:
  Cost: Action
  'Damage: 2~12': 2d6 Piercing
  Details:
  - DEX Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
---

# Open Wounds

**Open Wounds** is a [redcap](../../races/redcap.md) action which causes an enemy to [Bleed](../../conditions/bleeding.md).

## Description

Rend a creature's flesh and make them [Bleed](../../conditions/bleeding.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12**: 2d6 [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)

## Technical details

UIDs

`Target_OpenWounds_Redcap`

Version classified as a cantrip

`Target_LOW_BlushingMermaid_Redcap_OpenWounds`

Version classified as a level 5 spell

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsSpell](../../spells/technical/isspell-spell-flag.md)

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## How to learn

Used by creatures: [Redcap](../../races/redcap.md)
