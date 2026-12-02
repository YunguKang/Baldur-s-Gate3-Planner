---
id: multiattack-flind
title_en: Multiattack (Flind)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Flind)
source_revision: 421154
source_lastmod: '2026-11-28T13:27:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee weapon attacks
- Actions
- Sources of Psychic damage
uids:
- Target_Multiattack_Gnoll_Flind_Melee
properties:
  Cost: Action
  'Damage: 3~30': Normal weapon damage + Normal weapon damage + 3d10 Psychic + Normal weapon damage
  Details:
  - Melee Weapon Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Multiattack (Flind)

> This article is about the melee Multiattack action used by Flind. For the version used by normal Gnolls, see [Multiattack (Gnoll)](https://bg3.wiki/wiki/Multiattack_(Gnoll)). For the ranged Multiattack used by Flind, see [Multiattack (Ranged)](https://bg3.wiki/wiki/Multiattack_(Ranged)). For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is a class action that allows [Flind](https://bg3.wiki/wiki/Flind) to hit an enemy three times with different flails after entering a [Frenzied Fury](https://bg3.wiki/wiki/Frenzied_Fury_(condition)) beginning with [Seething Fury](https://bg3.wiki/wiki/Seething_Fury).

## Description

Aim one [Flail of Madness](https://bg3.wiki/wiki/Flail_of_Madness), one [Flail of Pain](https://bg3.wiki/wiki/Flail_of_Pain), and one [Flail of Paralysis](https://bg3.wiki/wiki/Flail_of_Paralysis) at a target.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 3~30**: Normal weapon damage + Normal weapon damage+ 3d10 [Psychic](https://bg3.wiki/wiki/Psychic) + Normal weapon damage
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Multiattack_Gnoll_Flind_Melee`

Spell flags

[IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Madness

**[Madness](https://bg3.wiki/wiki/Madness)**

Duration: 1 turn

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- [Hostile](https://bg3.wiki/wiki/Hostile) to everyone in the vicinity.

## Condition: Paralysed

**[Paralysed](https://bg3.wiki/wiki/Paralysed)**

Duration: 1 turn

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction).
- Attacks against the entity are always [critical hits](https://bg3.wiki/wiki/Critical_hit) if the attacker is within 3 m (10 ft).
- Attack rolls against the entity have [Advantage](https://bg3.wiki/wiki/Advantage).
- Affected entity automatically fails all [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).

## How to learn

Granted by spells:

- [Seething Fury](https://bg3.wiki/wiki/Seething_Fury)

Used by creatures: [Flind](https://bg3.wiki/wiki/Flind)
