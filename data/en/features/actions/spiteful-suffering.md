---
id: spiteful-suffering
title_en: Spiteful Suffering
section: features/actions
source_url: https://bg3.wiki/wiki/Spiteful_Suffering
source_revision: 423485
source_lastmod: '2026-11-28T13:23:27Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Charisma saving throws
- Actions
- Channel Oath actions
- Sources of Necrotic damage
uids:
- Target_SpitefulSuffering
properties:
  Cost: Action + Channel Oath Charge
  'Damage: 1~4 + modifiers': 1d4 + Charisma modifier Necrotic (per turn)
  Details:
  - CHA Save (Spell save DC)
  - 'Range: 3 m (10 ft)'
  - 'Duration: 3 turns'
---

# Spiteful Suffering

**Spiteful Suffering** is a [Channel Oath](../other/channel-oath-charge.md) action available to [Oathbreaker](../../classes/subclasses/oathbreaker.md) paladins. This ability allows these paladins to steep their enemies in darkness, causing necrotic damage and leaving them susceptible to attacks.

## Description

Steep an enemy in the darkness that churns within you. The target takes 1d4 + [Charisma Modifier](../../core-rules/abilities.md) [Necrotic](../../core-rules/damage-types/necrotic.md) damage each turn and [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Channel Oath Charge](../other/channel-oath-charge.md)
- **Damage: 1~4 + modifiers**: 1d4 + [Charisma modifier](../../core-rules/abilities/charisma.md) [Necrotic](../../core-rules/damage-types/necrotic.md) (per turn)
- **Details**
  - [CHA](../../core-rules/abilities/charisma.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 3 m (10 ft)
  - Duration: 3 turns

## Technical details

UID

`Target_SpitefulSuffering`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Spiteful Suffering

**[Spiteful Suffering](https://bg3.wiki/wiki/Spiteful_Suffering_(condition))**

Duration: 3 turns

[CHA](../../core-rules/abilities/charisma.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity takes 1d4 + [Charisma Modifier](../../core-rules/abilities.md) [Necrotic](../../core-rules/damage-types/necrotic.md) damage each turn and [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md).
- At the start of each turn, the affected entity makes a [Charisma](../../core-rules/abilities/charisma.md) [Saving Throw](../../core-rules/saving-throws.md) to remove this effect.

## How to learn

Classes:

- Class level 1: [Oathbreaker](../../classes/subclasses/oathbreaker.md)

## Notes

- In addition to the initial saving throw, the target makes saving throws at the start of each turn to remove the effect.
