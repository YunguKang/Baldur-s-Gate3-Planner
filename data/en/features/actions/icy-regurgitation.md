---
id: icy-regurgitation
title_en: Icy Regurgitation
section: features/actions
source_url: https://bg3.wiki/wiki/Icy_Regurgitation
source_revision: 289047
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Cold damage
uids:
- Projectile_Belch_Cold_Brewer
properties:
  Cost: Action
  'Damage: 6~60 + modifiers': 6d10 + Strength modifier Cold
  Details:
  - 'CON Save (DC 16) (On Save: Target still takes half damage.)'
  - 'Range: 4 m (13 ft)'
  - 'Creates Area: Ice'
  - 'Recharge: Per turn'
---

# Icy Regurgitation

**Icy Regurgitation** is a action available to [Thisobald Thorm](../../creatures/thisobald-thorm.md) while he has the condition [Cold Reflux](../../conditions/cold-reflux.md). He vomits up an ice cloud in an area and becomes slightly more inebriated.

## Description

A sip from the Brewer's special booze causes him to vomit ice that can [Chill](../../conditions/chilled.md) those it hits.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~60 + modifiers**: 6d10 + [Strength modifier](../../core-rules/abilities/strength.md) [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16) (On Save: Target still takes half damage.)
  - Range: 4 m (13 ft)
  - Creates Area: Ice
  - Recharge: Per turn

## Technical details

UID

`Projectile_Belch_Cold_Brewer`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Chilled

**[Chilled](../../conditions/chilled.md)**

Duration: 2 turns

- Affected entity is [vulnerable](../../core-rules/resistances.md) to [Cold](../../core-rules/damage-types/cold.md) damage and [resistant](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage.
- Applying [Wet](../../conditions/wet.md) to a chilled entity will make it [Frozen](../../conditions/frozen.md) for Duration: 1 turn.

## Condition: Moderately Inebriated

**[Moderately Inebriated](../../conditions/moderately-inebriated.md)**

- Each sip of his special brew makes Thisobald more intoxicated.
- He has [Disadvantage](../../core-rules/advantage.md) on Charisma and Dexterity [Checks](../../core-rules/abilities.md), and has started hallucinating imps.

## Area: Ice

**[Ice](../../core-rules/surfaces/ice.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Difficult terrain - [movement speed](../../core-rules/resources.md) is halved and creatures may fall Prone. Type: [Surface](../../core-rules/areas.md) Condition: Prone **[Prone](../../conditions/prone.md)**Duration: 1 turn[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).<br>• Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.<br>• A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.<br>• Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).<br>• If a creatures falls Prone on its turn, the turn immediately ends. Condition: Difficult Terrain **[Difficult Terrain](../../conditions/difficult-terrain.md)**Duration: Whilst on surface • [Movement Speed](../../core-rules/resources.md) halved

## How to learn

Used by creatures: [Thisobald Thorm](../../creatures/thisobald-thorm.md)

## Notes

- After using this action, Thisobald can use [Poison Hallucination](poison-hallucination.md) a single time.
