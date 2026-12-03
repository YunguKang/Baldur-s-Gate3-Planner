---
id: concussive-burst
title_en: Concussive Burst
section: features/actions
source_url: https://bg3.wiki/wiki/Concussive_Burst
source_revision: 339488
source_lastmod: '2026-11-28T13:25:29Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Actions
- Sources of Thunder damage
- Bugs
- Actions that push or pull
uids:
- Zone_ConcussiveBlast_Orthon
properties:
  Cost: Action
  'Damage: 5~40': 5d8 Thunder
  Details:
  - 'Attack Roll (On Miss: Targets still take half damage and are not pushed back.)'
  - 'Melee: 1.5 m (5 ft)'
  - 'AoE: 8 m (27 ft) Cone'
  - 'Pushes: 8 m (27 ft)'
  - 'Recharge: Per turn'
---

# Concussive Burst

**Concussive Burst** is a class action available to [Yurgir](../../creatures/yurgir.md) that deals [Thunder](../../core-rules/damage-types/thunder.md) damage to nearby creatures and knocks them backwards 8 m (27 ft). It functions similarly to [Thunderwave](../../spells/level-1/thunderwave.md).

## Description

A thunderous blast that ripples over your foes and pushes them back.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 5~40**: 5d8 [Thunder](../../core-rules/damage-types/thunder.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md) (On Miss: Targets still take half damage and are not pushed back.)
  - Melee: 1.5 m (5 ft)
  - AoE: 8 m (27 ft) Cone
  - Pushes: 8 m (27 ft)
  - Recharge: Per turn

## Technical details

UID

`Zone_ConcussiveBlast_Orthon`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## How to learn

Used by creatures: [Yurgir](../../creatures/yurgir.md)

## Bugs

- The in-game tooltip says this attack involves a Constitution saving throw, but it actually uses an attack roll.
