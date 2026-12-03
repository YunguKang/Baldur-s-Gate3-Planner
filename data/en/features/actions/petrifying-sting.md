---
id: petrifying-sting
title_en: Petrifying Sting
section: features/actions
source_url: https://bg3.wiki/wiki/Petrifying_Sting
source_revision: 409869
source_lastmod: '2026-11-28T13:24:36Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Poison damage
uids:
- Target_LOW_DevilsFee_Gold
properties:
  Cost: Action
  'Damage: 10~60': 10d6 Poison
  Details:
  - 'CON Save (DC 18) (On Save: Target still takes half damage.)'
  - 'Melee: 1.5 m (5 ft)'
---

# Petrifying Sting

**Petrifying String** is an action used by [Gilded Imps](../../creatures/gilded-imp.md) that can temporarily turn foes to gold.

## Description

Mercilessly sting a foe and possibly inflict [Mammon's Hold](../../conditions/mammons-hold.md), turning them temporarily to gold.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 10~60**: 10d6 [Poison](../../core-rules/damage-types/poison.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18) (On Save: Target still takes half damage.)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_LOW_DevilsFee_Gold`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), IsSwarmAttack

## Condition: Mammon's Hold

**[Mammon's Hold](../../conditions/mammons-hold.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18)

- Affected entity has been temporarily transformed into gold. It can't move or take [actions](../../core-rules/resources.md), [bonus actions](../../core-rules/resources.md), or [reactions](../../core-rules/resources.md).
- Immune to [Poisoned](../../conditions/technical/poisoned-status-group.md)
- Cannot be [Disarmed](../../conditions/weapon-dropped.md).

## How to learn

Used by creatures: [Gilded Imp](../../creatures/gilded-imp.md)
