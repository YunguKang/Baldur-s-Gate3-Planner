---
id: rotting-regurgitation
title_en: Rotting Regurgitation
section: features/actions
source_url: https://bg3.wiki/wiki/Rotting_Regurgitation
source_revision: 340941
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Necrotic damage
- Bugs
uids:
- Projectile_Belch_Necro_Brewer
properties:
  Cost: Action
  'Damage: 8~80 + modifiers': 8d10 + Strength modifier Necrotic
  Details:
  - 'CON Save (DC 18) (On Save: Targets still take half damage.)'
  - 'Range: 4 m (13 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Recharge: Per turn'
---

# Rotting Regurgitation

**Rotting Regurgitation** is a action available to [Thisobald Thorm](../../creatures/thisobald-thorm.md) while he has the condition [Rotten Reflux](../../conditions/rotten-reflux.md). He vomits up a necrotic fluid in an area and becomes slightly more inebriated.

## Description

A sip from the Brewer's special booze causes him to vomit a necrotic fluid.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 8~80 + modifiers**: 8d10 + [Strength modifier](../../core-rules/abilities/strength.md) [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18) (On Save: Targets still take half damage.)
  - Range: 4 m (13 ft)
  - AoE: 3 m (10 ft) Radius
  - Recharge: Per turn

## Technical details

UID

`Projectile_Belch_Necro_Brewer`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Moderately Inebriated

**[Moderately Inebriated](../../conditions/moderately-inebriated.md)**

- Each sip of his special brew makes Thisobald more intoxicated.
- He has [Disadvantage](../../core-rules/advantage.md) on Charisma and Dexterity [Checks](../../core-rules/abilities.md), and has started hallucinating imps.

## How to learn

Used by creatures: [Thisobald Thorm](../../creatures/thisobald-thorm.md)

## Bugs

- Supposed to create a surface called [Black Puddle](../../core-rules/surfaces/black-puddle-surface.md) according to game data, but this doesn't seem to trigger.
