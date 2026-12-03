---
id: fiery-regurgitation
title_en: Fiery Regurgitation
section: features/actions
source_url: https://bg3.wiki/wiki/Fiery_Regurgitation
source_revision: 288291
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Fire damage
uids:
- Projectile_Belch_Fire_Brewer
properties:
  Cost: Action
  'Damage: 6~60 + modifiers': 6d10 + Strength modifier Fire
  Details:
  - 'CON Save (On Save: Targets still take half damage.)'
  - 'Range: 4 m (13 ft)'
  - 'AoE: 2 m (7 ft) Radius'
  - 'Creates Area: Fire'
  - 'Recharge: Per turn'
---

# Fiery Regurgitation

**Fiery Regurgitation** is a action available to [Thisobald Thorm](../../creatures/thisobald-thorm.md) while he has the condition [Burning Reflux](../../conditions/burning-reflux.md). He vomits up fire in an area and becomes slightly more inebriated.

## Description

A sip from the Brewer's special booze causes him to vomit fire.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~60 + modifiers**: 6d10 + [Strength modifier](../../core-rules/abilities/strength.md) [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: 4 m (13 ft)
  - AoE: 2 m (7 ft) Radius
  - Creates Area: Fire
  - Recharge: Per turn

## Technical details

UID

`Projectile_Belch_Fire_Brewer`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Moderately Inebriated

**[Moderately Inebriated](../../conditions/moderately-inebriated.md)**

- Each sip of his special brew makes Thisobald more intoxicated.
- He has [Disadvantage](../../core-rules/advantage.md) on Charisma and Dexterity [Checks](../../core-rules/abilities.md), and has started hallucinating imps.

## Area: Fire

**[Fire](../../core-rules/surfaces/fire-surface.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Deals 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn. Type: [Surface](../../core-rules/areas.md) Condition: Burning **[Burning](../../conditions/burning.md)**Duration: 1 turn • Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Used by creatures: [Thisobald Thorm](../../creatures/thisobald-thorm.md)

## Notes

- After using this action, Thisobald can use [Cold Hallucination](cold-hallucination.md) a single time.
