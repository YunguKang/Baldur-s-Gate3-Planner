---
id: hellfire-missiles
title_en: Hellfire Missiles
section: features/actions
source_url: https://bg3.wiki/wiki/Hellfire_Missiles
source_revision: 390175
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Sources of Fire damage
- Bugs
uids:
- ProjectileStrike_SteelWatcher_Quadruped_HellfireMissiles
properties:
  Cost: Action
  'Damage: 4~24': 4d6 Fire (Per missile)
  Details:
  - 'Range: 100 m (333 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Targets: 24 random points chosen by the Targeting Protocol'
  - 'Creates Area: Hellfire'
---

# Hellfire Missiles

**Hellfire Missiles** is an action used by the [Steel Watcher Titan](../../creatures/steel-watcher-titan.md) after first aiming and priming the missiles with [Targeting Protocol: Hellfire Missiles](targeting-protocol-hellfire-missiles.md). This ability launches 24 hellfire missiles that saturate an area in Hellfire and deal fire damage with each missile strike.

## Description

Shoot 24 hellfire missiles upwards that rain down on enemies. Each missile deals 4d6 [Fire](../../core-rules/damage-types/fire.md) damage.

Hellfire ignores [Resistance](../../core-rules/resistances.md) and [Immunity](../../core-rules/resistances.md) to Fire damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~24**: 4d6 [Fire](../../core-rules/damage-types/fire.md) (Per missile)
- **Details**
  - Range: 100 m (333 ft)
  - AoE: 6 m (20 ft) Radius
  - Targets: 24 random points chosen by the [Targeting Protocol](targeting-protocol-hellfire-missiles.md)
  - Creates Area: Hellfire

## Technical details

UID

`ProjectileStrike_SteelWatcher_Quadruped_HellfireMissiles`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), CannotRotate

## Area: Hellfire

**[Hellfire](../../core-rules/surfaces/hellfire.md)**Duration: 1 turnAoE: 6 m (20 ft) Radius Deals 6d6 Fire damage per turn that ignores [Resistances](../../core-rules/resistances.md) and [Immunities](../../core-rules/resistances.md). Type: [Surface](../../core-rules/areas.md) Condition: Roiling Hellfire **[Roiling Hellfire](../../conditions/roiling-hellfire.md)**Duration: Whilst on surface • Flames from the heart of Avernus engulf this entity, inflicting 6d6 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Used by creatures: [Steel Watcher Titan](../../creatures/steel-watcher-titan.md)

## Bugs

- Despite the description omitting any mention of a saving throw, the game code configures this action with a Dexterity saving throw that halves damage on success. However, because the action is executed via a script rather than directly by the Steel Watcher Titan, targeted creatures do not actually roll a saving throw. Consequently, passive features like [Evasion](../passive/evasion.md) and [Shield Master: Block](../passive/shield-master-block.md) do not trigger, even though the action possesses the `CanAreaDamageEvade` flag.
