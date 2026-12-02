---
id: goading-attack-melee
title_en: Goading Attack (Melee)
section: features/actions
source_url: https://bg3.wiki/wiki/Goading_Attack_(Melee)
source_revision: 448883
source_lastmod: '2026-11-28T13:25:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Wisdom saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Combat manoeuvres
- Bugs
uids:
- Target_GoadingAttack
properties:
  Cost: Action
  Cost on hit: Superiority Die
  Damage: Normal weapon damage + Superiority Die
  Details:
  - Melee Weapon Attack Roll
  - WIS Save (Weapon action DC)
  - 'Range: Normal weapon range'
---

# Goading Attack (Melee)

> This article is about the melee weapon action. For the ranged version, see [Goading Attack (Ranged)](https://bg3.wiki/wiki/Goading_Attack_(Ranged)). For the passive feature that grants both weapon actions, see [Goading Attack](https://bg3.wiki/wiki/Goading_Attack).

**Goading Attack (Melee)** is a [Battle Master](https://bg3.wiki/wiki/Battle_Master) weapon action. This combat manoeuvre allows the Battle Master to taunt another creature into attack it while doing a bit of extra damage.

## Description

Goad an enemy into attacking only you. It gains [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on attack rolls against anyone but you.*[See: Bugs]*

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Cost on hit**: [Superiority Die](https://bg3.wiki/wiki/Superiority_Die)
- **Damage**: Normal weapon damage+ [Superiority Die](https://bg3.wiki/wiki/Battlemaster#Superiority_dice)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))
  - Range: Normal weapon range

## At higher levels

At level 10 with [Improved Combat Superiority](https://bg3.wiki/wiki/Improved_Combat_Superiority) the damage bonus increases from 1d8 to 1d10.

## Technical details

UID

`Target_GoadingAttack`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Goaded (Goading Attack)

**[Goaded](https://bg3.wiki/wiki/Goaded_(Goading_Attack))**

Duration: 1 turn

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))

- [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on Attack Rolls against targets other than the spellcaster.

## How to learn

Classes:

- Class level 3: [Battle Master](https://bg3.wiki/wiki/Battle_Master)

Granted by features:

- [Goading Attack](https://bg3.wiki/wiki/Goading_Attack)

## Bugs

- The target has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on *all* attacks, even against the goading attacker.
