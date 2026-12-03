---
id: shadowy-claws
title_en: Shadowy Claws
section: features/actions
source_url: https://bg3.wiki/wiki/Shadowy_Claws
source_revision: 340911
source_lastmod: '2026-11-28T13:27:52Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Slashing damage
- Sources of Necrotic damage
- Bugs
- Actions that push or pull
uids:
- Target_TWN_Owlbear_ShadowClaws
properties:
  Cost: Action
  'Damage: 5~40 + modifiers': 2d8 + Strength modifier Slashing + 3d8 Necrotic
  Details:
  - Melee Unarmed Attack Roll
  - 'Range: 2.5 m (8 ft)'
  - 'Pushes: 1.5 m (5 ft)'
---

# Shadowy Claws

**Shadowy Claws** is a class action that [Shadow Plush](../../creatures/shadow-plush.md) uses as its basic attack.

## Description

Lash out with deadly claws and push the target back 1.5 m (5 ft).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 5~40 + modifiers**: 2d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 3d8 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Range: 2.5 m (8 ft)
  - Pushes: 1.5 m (5 ft)

## Technical details

UID

`Target_TWN_Owlbear_ShadowClaws`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Shadow Plush](../../creatures/shadow-plush.md)

## Bugs

- The in-game tooltip says that this attack deals 2d8 [Necrotic](../../core-rules/damage-types/necrotic.md) bonus damage, but it actually deals 3d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage.
