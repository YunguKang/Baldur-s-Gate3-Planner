---
id: mind-screech
title_en: Mind Screech
section: features/actions
source_url: https://bg3.wiki/wiki/Mind_Screech
source_revision: 339450
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Sources of Psychic damage
- Actions that push or pull
uids:
- Zone_MindScreech_Nurse
properties:
  Cost: Action
  'Damage: 4~24': 4d6 Psychic
  Details:
  - 'WIS Save (On Save: Target still takes half damage.)'
  - 'AoE: 5 m (17 ft) Cone'
  - 'Pushes: 3 m (10 ft)'
  - 'Recharge: Per turn'
---

# Mind Screech

**Mind Screech** is a class actions used by [Malus Thorm](../../creatures/malus-thorm.md)'s nurses that allow them to attack their target's soul, confusing their target.

## Description

Wrench at a foe's soul and inflict [Confusion](../../conditions/confused.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~24**: 4d6 [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) (On Save: Target still takes half damage.)
  - AoE: 5 m (17 ft) Cone
  - Pushes: 3 m (10 ft)
  - Recharge: Per turn

## Technical details

UID

`Zone_MindScreech_Nurse`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Confused

**[Confused](../../conditions/confused.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 9)

- Affected entity is [hostile](../../core-rules/hostile.md) to everyone, wanders around aimlessly, and occasionally skips turns in its stupor

## How to learn

Used by creatures: [Sister Vanessa](https://bg3.wiki/wiki/Sister_Vanessa), [Sister Anya](https://bg3.wiki/wiki/Sister_Anya), [Sister Geanne](https://bg3.wiki/wiki/Sister_Geanne), [Sister Hunna](https://bg3.wiki/wiki/Sister_Hunna), [Sister Lidwin](https://bg3.wiki/wiki/Sister_Lidwin), and [Sister Sinda](https://bg3.wiki/wiki/Sister_Sinda)
