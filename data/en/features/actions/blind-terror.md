---
id: blind-terror
title_en: Blind Terror
section: features/actions
source_url: https://bg3.wiki/wiki/Blind_Terror
source_revision: 404316
source_lastmod: '2026-11-28T13:28:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Sources of Psychic damage
- Bugs
uids:
- Shout_Fear_TollCollector_Face
properties:
  Cost: Action
  'Damage: 4~18': 2d8 + 2 Psychic
  Details:
  - 'WIS Save (DC 10) (On Save: Targets still take full damage but are not Frightened.)'
  - 'AoE: 4 m (13 ft) Radius'
  - 'Recharge: Per turn'
---

# Blind Terror

**Blind Terror** is a class action used by the [Visage of Cowardice](../../creatures/visage-of-cowardice.md) to damage and frighten enemies in an area.

## Description

[Frighten](../../conditions/frightened.md) and [Blind](../../conditions/blinded.md) a foe.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~18**: 2d8 + 2 [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 10) (On Save: Targets still take full damage but are not [Frightened](../../conditions/frightened.md).)
  - AoE: 4 m (13 ft) Radius
  - Recharge: Per turn

## Technical details

UID

`Shout_Fear_TollCollector_Face`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 10)

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Used by creatures: [Visage of Cowardice](../../creatures/visage-of-cowardice.md)

## Bugs

- Despite the description, this ability does not inflict the Blinded condition
