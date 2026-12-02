---
id: acid-breath
title_en: Acid Breath
section: features/actions
source_url: https://bg3.wiki/wiki/Acid_Breath
source_revision: 391128
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Acid damage
- Bugs
- Breath weapons
uids:
- Zone_BreathWeapon_Acid
properties:
  Cost: Action
  'Damage: 2~12': 2d6 Acid
  Details:
  - 'DEX Save (DC 8 + Constitution modifier + Proficiency Bonus) (On Save: Target still takes half damage.)'
  - 'Range: Self'
  - 'AoE: 5 m (17 ft) Line'
  - 'Recharge: Short rest'
---

# Acid Breath

**Acid Breath** is a [dragonborn](https://bg3.wiki/wiki/Dragonborn) racial [breath weapon](https://bg3.wiki/wiki/Breath_weapon). This action allows them to breathe a column of damaging acid in a target direction.

## Description

Spew forth a line of acid.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~12**: 2d6 [Acid](https://bg3.wiki/wiki/Acid)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 8 + [Constitution](https://bg3.wiki/wiki/Constitution) modifier + [Proficiency Bonus](https://bg3.wiki/wiki/Proficiency_Bonus)) (On Save: Target still takes half damage.)
  - Range: Self
  - AoE: 5 m (17 ft) Line
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## At higher levels

- At [character level](https://bg3.wiki/wiki/Character_level) 6, the damage increases to 3d6 [Acid](https://bg3.wiki/wiki/Acid).
- At character level 11, the damage increases to 4d6 [Acid](https://bg3.wiki/wiki/Acid).

## Technical details

UID

`Zone_BreathWeapon_Acid`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag))

## How to learn

Races:

- Character level 1: [Black Dragonborn](https://bg3.wiki/wiki/Black_Dragonborn) and [Copper Dragonborn](https://bg3.wiki/wiki/Copper_Dragonborn)

(*Character level* is the sum of all class levels for a multi-classed character.)

## Notes

- Breath weapons use [spell save DC](https://bg3.wiki/wiki/Spell_save_DC) calculated using [Constitution](https://bg3.wiki/wiki/Constitution). This means that, despite the unusual casting ability, breath weapons still benefit from [anything that improves spell save DC](https://bg3.wiki/wiki/List_of_sources_that_affect_Spell_Save_DC).

## Bugs

- The tooltip incorrectly describes the area of effect as a cone, when it is instead a line.
