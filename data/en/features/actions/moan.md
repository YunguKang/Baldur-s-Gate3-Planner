---
id: moan
title_en: Moan
section: features/actions
source_url: https://bg3.wiki/wiki/Moan
source_revision: 440490
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Sources of Psychic damage
uids:
- Shout_Moan_Cloaker
properties:
  Cost: Action
  'Damage: 1~6': 1d6 Psychic
  Details:
  - WIS Save (Spell save DC)
  - 'Range: Self'
  - 'AoE: 4 m (13 ft) Radius'
---

# Moan

**Moan** is an action available to [Phantasms](phantasms.md) that lets them deal psychic damage and [Frighten](../../conditions/frightened.md) enemies.

## Description

Produce a piercing moan and Frighten nearby creatures.

No effect on aberrations.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~6**: 1d6 [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: Self
  - AoE: 4 m (13 ft) Radius

## Technical details

UID

`Shout_Moan_Cloaker`

Spell flags

[HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md)

## Condition: Frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Used by creatures: [Cloaker](../../races/cloaker.md)

## Notes

- [Aberrations](../../races/aberration.md) are immune to this effect.
