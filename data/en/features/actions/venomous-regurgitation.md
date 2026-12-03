---
id: venomous-regurgitation
title_en: Venomous Regurgitation
section: features/actions
source_url: https://bg3.wiki/wiki/Venomous_Regurgitation
source_revision: 414459
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Poison damage
uids:
- Projectile_Belch_Poison_Brewer
properties:
  Cost: Action
  'Damage: 6~48 + modifiers': 6d8 + Strength modifier Poison
  Details:
  - 'CON Save (DC 16) (On Save: Targets still take half damage.)'
  - 'Range: 4 m (13 ft)'
  - 'Creates Area: Simple Toxin'
  - 'Recharge: Per turn'
---

# Venomous Regurgitation

**Venomous Regurgitation** is a action available to [Thisobald Thorm](../../creatures/thisobald-thorm.md) while he has the condition **Toxic Reflux**. He vomits up poison in an area and becomes slightly more inebriated.

## Description

A sip from the Brewer's special booze causes him to vomit a toxic fluid that can [Poison](../../conditions/poisoned.md) those it hits.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~48 + modifiers**: 6d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Poison](../../core-rules/damage-types/poison.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16) (On Save: Targets still take half damage.)
  - Range: 4 m (13 ft)
  - Creates Area: Simple Toxin
  - Recharge: Per turn

## Technical details

UID

`Projectile_Belch_Poison_Brewer`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Poisoned

**[Poisoned](../../conditions/poisoned.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16)

- Suffers [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).

## Condition: Moderately Inebriated

**[Moderately Inebriated](../../conditions/moderately-inebriated.md)**

- Each sip of his special brew makes Thisobald more intoxicated.
- He has [Disadvantage](../../core-rules/advantage.md) on Charisma and Dexterity [Checks](../../core-rules/abilities.md), and has started hallucinating imps.

## Area: Simple Toxin

**[Simple Toxin](../../core-rules/surfaces/simple-toxin-surface.md)**Duration: 2 turns Applies Poisoned. Type: [Surface](../../core-rules/areas.md) Condition: Simple Toxin **[Simple Toxin](../../conditions/simple-toxin-condition.md)**Duration: 1 turn[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Affected entity takes 1d4 [Poison](../../core-rules/damage-types/poison.md) damage at the end of its next turn.

## How to learn

Used by creatures: [Thisobald Thorm](../../creatures/thisobald-thorm.md)
