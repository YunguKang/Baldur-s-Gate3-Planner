---
id: break-of-dawn
title_en: Break of Dawn
section: features/actions
source_url: https://bg3.wiki/wiki/Break_of_Dawn
source_revision: 429263
source_lastmod: '2026-11-28T13:28:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Radiant damage
- Bugs
- Actions that push or pull
uids:
- Zone_CRE_PulseTrap_Blast
properties:
  Cost: Action
  'Damage: 1~6': 1d6 Radiant (Constitution Saving Throw to negate)
  Details:
  - 'CON Save (DC 18) (On Save: Targets are not pushed back.)'
  - 'Melee: 1.5 m (5 ft)'
  - 'AoE: 20 m (67 ft) Cone'
  - 'Pushes: 8 m (27 ft)'
---

# Break of Dawn

**Break of Dawn** is an action used by Dawnbreaker traps in the [Rosymorn Monastery](https://bg3.wiki/wiki/Rosymorn_Monastery) to push invaders to their deaths.

## Description

Emit a pulse of energy and possibly push all nearby creatures and objects away and knock them [Prone](https://bg3.wiki/wiki/Prone).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~6**: 1d6 [Radiant](https://bg3.wiki/wiki/Radiant) ([Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to negate)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 18) (On Save: Targets are not pushed back.)
  - Melee: 1.5 m (5 ft)
  - AoE: 20 m (67 ft) Cone
  - Pushes: 8 m (27 ft)

## Technical details

UID

`Zone_CRE_PulseTrap_Blast`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsTrap](https://bg3.wiki/wiki/IsTrap_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 1 turn

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 18)

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Other ways to learn:

- Triggered by the [Dawnbreaker](https://bg3.wiki/wiki/Dawnbreaker) trap in the [Rosymorn Monastery](https://bg3.wiki/wiki/Rosymorn_Monastery).

## Bugs

- The tooltip incorrectly states "Targets still take half damage" when instead they are neither pushed back nor made prone.
