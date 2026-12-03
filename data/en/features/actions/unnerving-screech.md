---
id: unnerving-screech
title_en: Unnerving Screech
section: features/actions
source_url: https://bg3.wiki/wiki/Unnerving_Screech
source_revision: 339455
source_lastmod: '2026-11-28T13:28:52Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Sources of Psychic damage
- Actions that push or pull
uids:
- Zone_LOW_OskarsBeloved_MindScreech_Easy
properties:
  Cost: Action
  'Damage: 4~24': 4d6 Psychic
  Details:
  - 'WIS Save (DC 9) (On Save: Target still takes half damage.)'
  - 'Range: Self'
  - 'AoE: 5 m (17 ft) Radius'
  - 'Pushes: 3 m (10 ft)'
---

# Unnerving Screech

**Unnerving Screech** is a class action used by [Tormented Soul](../../creatures/tormented-soul.md) on lower difficulties. In Tactician difficulty, it is replaced with [Animus Screech](animus-screech.md).

## Description

Screech into your target's soul, wounding them and possibly making them [Unnerved](../../conditions/unnerved.md)

Can only have temporary hit points from one source.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~24**: 4d6 [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 9) (On Save: Target still takes half damage.)
  - Range: Self
  - AoE: 5 m (17 ft) Radius
  - Pushes: 3 m (10 ft)

## Technical details

UID

`Zone_LOW_OskarsBeloved_MindScreech_Easy`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Unnerved

**[Unnerved](../../conditions/unnerved.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 9)

- This entity cannot take [Actions](../../core-rules/resources.md) as their courage has been stifled by a ghost.

## How to learn

Used by creatures: [Tormented Soul](../../creatures/tormented-soul.md)
