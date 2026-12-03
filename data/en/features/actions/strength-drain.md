---
id: strength-drain
title_en: Strength Drain
section: features/actions
source_url: https://bg3.wiki/wiki/Strength_Drain
source_revision: 340920
source_lastmod: '2026-11-28T13:27:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Actions
- Sources of Necrotic damage
uids:
- Target_StrengthDrain_Shadow
properties:
  Cost: Action
  'Damage: 3~24': 3d8 Necrotic
  Details:
  - 'STR Save (DC 14) (On Save: Target takes 2d8 Necrotic damage instead.)'
  - 'Range: 4 m (13 ft)'
---

# Strength Drain

**Strength Drain** is a class action used by various [Shadows](../../races/shadow.md) to sap the [Strength](../../core-rules/abilities/strength.md) of targets.

## Description

Claw a foe's heart and possibly leech its [Strength](../../core-rules/abilities/strength.md) by 3. The target dies if its Strength is reduced to 0.

If the target is in bright light or daylight, it makes its [Saving Throw](../../core-rules/saving-throws.md) with [Advantage](../../core-rules/advantage.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~24**: 3d8 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14) (On Save: Target takes 2d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage instead.)
  - Range: 4 m (13 ft)

## Technical details

UID

`Target_StrengthDrain_Shadow`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Strength Drain

**[Strength Drain](../../conditions/strength-drain-condition.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- A shadow has drained the affected entity's [Strength](../../core-rules/abilities/strength.md) by 3.

## How to learn

Used by creatures: [Shadow](../../races/shadow.md)
