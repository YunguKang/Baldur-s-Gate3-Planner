---
id: touch-of-the-storm
title_en: Touch of the Storm
section: features/actions
source_url: https://bg3.wiki/wiki/Touch_of_the_Storm
source_revision: 371825
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee spell attacks
- Actions
- Ki actions
- Sources of Lightning damage
- Bugs
uids:
- Target_ShockingGrasp_Monk
properties:
  Cost: Action + Ki Point
  'Damage: 1~10': 1d10 Lightning
  Details:
  - Melee Spell Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Touch of the Storm

**Touch of the Storm** is an action that allows the [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements) monk to strike nearby enemies with lightning, causing them to be unable to use reactions. This is the monk's equivalent of [Shocking Grasp](https://bg3.wiki/wiki/Shocking_Grasp).

## Description

The target cannot use reactions. This spell has [Advantage](https://bg3.wiki/wiki/Advantage) on creatures with metal armour.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Ki Point](https://bg3.wiki/wiki/Ki_Point)
- **Damage: 1~10**: 1d10 [Lightning](https://bg3.wiki/wiki/Lightning)
- **Details**
  - Melee Spell [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)

## At higher levels

At level 9 with [Improved Elemental Casting](https://bg3.wiki/wiki/Improved_Elemental_Casting), the damage increases to 2d10 [Lightning](https://bg3.wiki/wiki/Lightning).

## Technical details

UID

`Target_ShockingGrasp_Monk`

Spell flags

DisableBlood, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Grants:

- [Martial Arts: Bonus Unarmed Strike](https://bg3.wiki/wiki/Martial_Arts:_Bonus_Unarmed_Strike)

## Condition: Shocking Grasp

**[Shocking Grasp](https://bg3.wiki/wiki/Shocking_Grasp_(condition))**

Duration: 1 turn

- Cannot take [Reactions](https://bg3.wiki/wiki/Reactions).

## How to learn

Classes:

- Class level 3: [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements)

## Bugs

- Unlike other Way of the Four Elements actions, this still retains its `HasVerbalComponent` SpellFlag from its parent spell [Shocking Grasp](https://bg3.wiki/wiki/Shocking_Grasp) and thus cannot be used while [Silenced](https://bg3.wiki/wiki/Silenced).
