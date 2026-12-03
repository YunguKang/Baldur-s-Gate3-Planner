---
id: acidic-regurgitation
title_en: Acidic Regurgitation
section: features/actions
source_url: https://bg3.wiki/wiki/Acidic_Regurgitation
source_revision: 282492
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Acid damage
uids:
- Projectile_Belch_Acid_Brewer
properties:
  Cost: Action
  'Damage: 6~48 + modifiers': 6d8 + Strength modifier Acid
  Details:
  - 'CON Save (DC 16) (On Save: Targets still take half damage.)'
  - 'Range: 4 m (13 ft)'
  - 'Creates Area: Acid'
  - 'Recharge: Per turn'
---

# Acidic Regurgitation

**Acidic Regurgitation** is an action available to [Thisobald Thorm](../../creatures/thisobald-thorm.md) while he has the condition [Acid Reflux](../../conditions/acid-reflux.md). He vomits up acid in an area and becomes slightly more inebriated.

## Description

A sip from the Brewer's special booze causes him to vomit acid, covering creatures and creating an acid puddle.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~48 + modifiers**: 6d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Acid](../../core-rules/damage-types/acid.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16) (On Save: Targets still take half damage.)
  - Range: 4 m (13 ft)
  - Creates Area: Acid
  - Recharge: Per turn

## Technical details

UID

`Projectile_Belch_Acid_Brewer`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Moderately Inebriated

**[Moderately Inebriated](../../conditions/moderately-inebriated.md)**

- Each sip of his special brew makes Thisobald more intoxicated.
- He has [Disadvantage](../../core-rules/advantage.md) on Charisma and Dexterity [Checks](../../core-rules/abilities.md), and has started hallucinating imps.

## Area: Acid

**[Acid](../../core-rules/surfaces/acid-surface.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Reduces [Armour Class](../../core-rules/armour-class.md) by 2. Type: [Surface](../../core-rules/areas.md) Condition: Acid **[Acid](../../conditions/acid-condition.md)**Duration: Whilst on surface • Reduces [Armour Class](../../core-rules/armour-class.md) by 2.

## How to learn

Used by creatures: [Thisobald Thorm](../../creatures/thisobald-thorm.md)

## Notes

- After using this action, Thisobald can use [Fire Hallucination](fire-hallucination.md) a single time.
