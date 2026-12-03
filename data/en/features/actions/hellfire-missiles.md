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

**Hellfire Missiles** is an action used by the [Steel Watcher Titan](https://bg3.wiki/wiki/Steel_Watcher_Titan) after first aiming and priming the missiles with [Targeting Protocol: Hellfire Missiles](https://bg3.wiki/wiki/Targeting_Protocol:_Hellfire_Missiles). This ability launches 24 hellfire missiles that saturate an area in Hellfire and deal fire damage with each missile strike.

## Description

Shoot 24 hellfire missiles upwards that rain down on enemies. Each missile deals 4d6 [Fire](https://bg3.wiki/wiki/Fire) damage.

Hellfire ignores [Resistance](https://bg3.wiki/wiki/Resistance) and [Immunity](https://bg3.wiki/wiki/Immune) to Fire damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 4~24**: 4d6 [Fire](https://bg3.wiki/wiki/Fire) (Per missile)
- **Details**
  - Range: 100 m (333 ft)
  - AoE: 6 m (20 ft) Radius
  - Targets: 24 random points chosen by the [Targeting Protocol](https://bg3.wiki/wiki/Targeting_Protocol:_Hellfire_Missiles)
  - Creates Area: Hellfire

## Technical details

UID

`ProjectileStrike_SteelWatcher_Quadruped_HellfireMissiles`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), CannotRotate

## Area: Hellfire

**[Hellfire](https://bg3.wiki/wiki/Hellfire)**Duration: 1 turnAoE: 6 m (20 ft) Radius Deals 6d6 Fire damage per turn that ignores [Resistances](https://bg3.wiki/wiki/Resistant) and [Immunities](https://bg3.wiki/wiki/Immune). Type: [Surface](https://bg3.wiki/wiki/Area#Surface) Condition: Roiling Hellfire **[Roiling Hellfire](https://bg3.wiki/wiki/Roiling_Hellfire)**Duration: Whilst on surface • Flames from the heart of Avernus engulf this entity, inflicting 6d6 [Fire](https://bg3.wiki/wiki/Fire) damage per turn.

## How to learn

Used by creatures: [Steel Watcher Titan](https://bg3.wiki/wiki/Steel_Watcher_Titan)

## Bugs

- Despite the description omitting any mention of a saving throw, the game code configures this action with a Dexterity saving throw that halves damage on success. However, because the action is executed via a script rather than directly by the Steel Watcher Titan, targeted creatures do not actually roll a saving throw. Consequently, passive features like [Evasion](https://bg3.wiki/wiki/Evasion) and [Shield Master: Block](https://bg3.wiki/wiki/Shield_Master:_Block) do not trigger, even though the action possesses the `CanAreaDamageEvade` flag.
