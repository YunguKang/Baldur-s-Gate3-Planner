---
id: moral-confinement
title_en: Moral Confinement
section: features/actions
source_url: https://bg3.wiki/wiki/Moral_Confinement
source_revision: 379780
source_lastmod: '2026-11-28T13:28:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Sources of Psychic damage
uids:
- Shout_Silence_TollCollector_Face
properties:
  Cost: Action
  'Damage: 4~18': 2d8 + 2 Psychic
  Details:
  - WIS Save
  - 'AoE: 4 m (13 ft) Radius'
  - 'Recharge: Per turn'
---

# Moral Confinement

**Moral Confinement** is a class action used by the [Visage of Heartlessness](../../creatures/visage-of-heartlessness.md) to damage enemies in an area.

## Description

Unleash a roar that wounds and [Silences](../../conditions/silenced.md) nearby foes.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~18**: 2d8 + 2 [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - AoE: 4 m (13 ft) Radius
  - Recharge: Per turn

## Technical details

UID

`Shout_Silence_TollCollector_Face`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Silenced

**[Silenced](../../conditions/silenced.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Creature can't speak or cast spells with a verbal component, and is immune to [Thunder](../../core-rules/damage-types/thunder.md) damage.

## How to learn

Used by creatures: [Visage of Heartlessness](../../creatures/visage-of-heartlessness.md)
