---
id: electrified-regurgitation
title_en: Electrified Regurgitation
section: features/actions
source_url: https://bg3.wiki/wiki/Electrified_Regurgitation
source_revision: 335625
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Lightning damage
uids:
- Projectile_Belch_Lightning_Brewer
properties:
  Cost: Action
  'Damage: 6~48 + modifiers': 6d8 + Strength modifier Lightning
  Details:
  - 'CON Save (DC 16) (On Save: Targets still take half damage.)'
  - 'Range: 4 m (13 ft)'
  - 'Creates Area: Electrified Water'
  - 'Recharge: Per turn'
---

# Electrified Regurgitation

**Electrified Regurgitation** is an action available to [Thisobald Thorm](../../creatures/thisobald-thorm.md) while he has the condition [Electrified Reflux](../../conditions/electrified-reflux.md). He vomits up electrified fluids in an area and becomes slightly more inebriated.

## Description

A sip from the Brewer's special booze causes him to vomit an electrified fluid that can [Stun](../../conditions/stunned.md) those it hits.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~48 + modifiers**: 6d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Lightning](../../core-rules/damage-types/lightning.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16) (On Save: Targets still take half damage.)
  - Range: 4 m (13 ft)
  - Creates Area: Electrified Water
  - Recharge: Per turn

## Technical details

UID

`Projectile_Belch_Lightning_Brewer`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Stunned

**[Stunned](../../conditions/stunned.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16)

- Affected creatures cannot move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Affected creatures automatically fail [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by [Freedom of Movement](../../spells/level-4/freedom-of-movement.md), [Greater Restoration](../../spells/level-5/greater-restoration.md), [Unshackling Strike](unshackling-strike.md).
- Attack Rolls against affected creatures have [Advantage](../../core-rules/advantage.md).
- Breaks [Concentration](../../core-rules/concentration.md) of target when applied

## Condition: Moderately Inebriated

**[Moderately Inebriated](../../conditions/moderately-inebriated.md)**

- Each sip of his special brew makes Thisobald more intoxicated.
- He has [Disadvantage](../../core-rules/advantage.md) on Charisma and Dexterity [Checks](../../core-rules/abilities.md), and has started hallucinating imps.

## Area: Electrified Water

**[Electrified Water](../../core-rules/surfaces/electrified-water.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Deals 1d4 [Lightning](../../core-rules/damage-types/lightning.md) damage per turn. Type: [Surface](../../core-rules/areas.md) Condition: Electrocuted **[Electrocuted](../../conditions/electrocuted.md)**Duration: Whilst on surface • Takes 1d4 [Lightning](../../core-rules/damage-types/lightning.md) damage at the start of each turn.

## How to learn

Used by creatures: [Thisobald Thorm](../../creatures/thisobald-thorm.md)

## Notes

- After using this action, Thisobald can use [Acid Hallucination](acid-hallucination.md) a single time.
