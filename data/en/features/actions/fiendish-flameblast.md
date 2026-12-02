---
id: fiendish-flameblast
title_en: Fiendish Flameblast
section: features/actions
source_url: https://bg3.wiki/wiki/Fiendish_Flameblast
source_revision: 447397
source_lastmod: '2026-11-28T13:28:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Bonus actions
- Sources of Force damage
- Sources of Fire damage
- Bugs
uids:
- Projectile_MineExplosion_Orthon
properties:
  Cost: Bonus Action
  'Damage: 8~64': 4d8 Force (halved on save) + 4d8 Fire (halved on save)
  Details:
  - DEX Save (DC 17)
  - 'AoE: 2 m (7 ft) Radius'
---

# Fiendish Flameblast

**Fiendish Flameblast** is a special class action used by a [Orthonic Handbomb](https://bg3.wiki/wiki/Orthonic_Handbomb) and [Sanguine Explosive](https://bg3.wiki/wiki/Sanguine_Explosive) when thrown.

## Description

Explode in a powerful blast that ignites creatures with [Burning](https://bg3.wiki/wiki/Burning_(Orthonic)).

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Damage: 8~64**: 4d8 [Force](https://bg3.wiki/wiki/Force) (halved on save)+ 4d8 [Fire](https://bg3.wiki/wiki/Fire) (halved on save)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 17)
  - AoE: 2 m (7 ft) Radius

## Technical details

UID

`Projectile_MineExplosion_Orthon`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), DisplayInItemTooltip, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Burning (Orthonic)

**[Burning](https://bg3.wiki/wiki/Burning_(Orthonic))**

Duration: 2 turns

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 17)

- Takes 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage per turn.

## How to learn

Other ways to learn:

- Used by the [Orthonic Handbomb](https://bg3.wiki/wiki/Orthonic_Handbomb) when thrown by [Yurgir](https://bg3.wiki/wiki/Yurgir).
- Used by the [Sanguine Explosive](https://bg3.wiki/wiki/Sanguine_Explosive) when thrown.

## Bugs

- The spell description states it should apply [Infernal Burning](https://bg3.wiki/wiki/Infernal_Burning), but it instead applies [Burning (Orthonic)](https://bg3.wiki/wiki/Burning_(Orthonic)).
