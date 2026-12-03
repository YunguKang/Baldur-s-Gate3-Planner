---
id: headbutt
title_en: Headbutt
section: features/actions
source_url: https://bg3.wiki/wiki/Headbutt
source_revision: 318015
source_lastmod: '2026-11-28T13:28:07Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
- Bugs
- Actions that push or pull
uids:
- Target_Headbutt_TollCollector_Face
properties:
  Cost: Action
  'Damage: 2~8 + modifiers': 2d4 + Strength modifier Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - 'STR Save (DC 8) (On Save: Target is not pushed.)'
  - 'Melee: 1.5 m (5 ft)'
  - 'Pushes: 2 m (7 ft)'
---

# Headbutt

**Headbutt** is a [class action](../../core-rules/actions.md) available to [Grim Visages](../../races/grim-visage.md). It deals bludgeoning damage and potentially knocks the target back 2 m (7 ft).

## Description

Smash a foe with your head.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~8 + modifiers**: 2d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 8) (On Save: Target is not pushed.)
  - Melee: 1.5 m (5 ft)
  - Pushes: 2 m (7 ft)

## Technical details

UID

`Target_Headbutt_TollCollector_Face`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Grim Visage](../../races/grim-visage.md)

## Bugs

- The in-game tooltip incorrectly lists this as [Piercing](../../core-rules/damage-types/piercing.md).
