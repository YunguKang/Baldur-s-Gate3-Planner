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

**Rotting Regurgitation** is a action available to [Thisobald Thorm](https://bg3.wiki/wiki/Thisobald_Thorm) while he has the condition [Rotten Reflux](https://bg3.wiki/wiki/Rotten_Reflux). He vomits up a necrotic fluid in an area and becomes slightly more inebriated.

## Description

A sip from the Brewer's special booze causes him to vomit a necrotic fluid.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 8~80 + modifiers**: 8d10 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Necrotic](https://bg3.wiki/wiki/Necrotic)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 18) (On Save: Targets still take half damage.)
  - Range: 4 m (13 ft)
  - AoE: 3 m (10 ft) Radius
  - Recharge: Per turn

## Technical details

UID

`Projectile_Belch_Necro_Brewer`

Spell flags

[IgnoreSilence](https://bg3.wiki/wiki/IgnoreSilence_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Moderately Inebriated

**[Moderately Inebriated](https://bg3.wiki/wiki/Moderately_Inebriated)**

- Each sip of his special brew makes Thisobald more intoxicated.
- He has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on Charisma and Dexterity [Checks](https://bg3.wiki/wiki/Ability_Check), and has started hallucinating imps.

## How to learn

Used by creatures: [Thisobald Thorm](https://bg3.wiki/wiki/Thisobald_Thorm)

## Bugs

- Supposed to create a surface called [Black Puddle](https://bg3.wiki/wiki/Black_Puddle_(surface)) according to game data, but this doesn't seem to trigger.
