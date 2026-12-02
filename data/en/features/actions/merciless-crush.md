---
id: merciless-crush
title_en: Merciless Crush
section: features/actions
source_url: https://bg3.wiki/wiki/Merciless_Crush
source_revision: 292540
source_lastmod: '2026-11-28T13:28:00Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Slashing damage
uids:
- Target_Crush_DarkVine_Giant
properties:
  Cost: Action
  'Damage: 4~24': 4d6 Slashing
  Details:
  - 'DEX Save (DC 16) (On Save: Targets still take half damage.)'
  - 'Range: 6 m (20 ft)'
  - 'AoE: 2 m (7 ft) Radius'
---

# Merciless Crush

**Merciless Crush** is a [class action](https://bg3.wiki/wiki/Class_action) used by [Giant Shadow Creepers](https://bg3.wiki/wiki/Giant_Shadow_Creeper). It can hit multiple nearby enemies with slashing damage and potentially knock them down.

## Description

Crush a foe and make them [Prone](https://bg3.wiki/wiki/Prone), unless they make a successful Dexterity save, which also halves the damage.

On a successful save, the target still takes half damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 4~24**: 4d6 [Slashing](https://bg3.wiki/wiki/Slashing)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 16) (On Save: Targets still take half damage.)
  - Range: 6 m (20 ft)
  - AoE: 2 m (7 ft) Radius

## Technical details

UID

`Target_Crush_DarkVine_Giant`

Spell flags

[IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 1 turn

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 16)

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Giant Shadow Creeper](https://bg3.wiki/wiki/Giant_Shadow_Creeper)
