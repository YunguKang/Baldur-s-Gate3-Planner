---
id: self-detonate
title_en: Self-Detonate
section: features/actions
source_url: https://bg3.wiki/wiki/Self-Detonate
source_revision: 437791
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Sources of Fire damage
- Bugs
uids:
- Projectile_SteelWatcher_Biped_SelfDestructExplosion
properties:
  Details:
  - 'DEX Save (DC 18) (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 5 m (17 ft) Radius'
---

# Self-Detonate

> This article is about the explosion triggered when a normal Steel Watcher is destroyed. For the version used by the Steel Watcher Titan, see [Self-Detonate (Steel Watcher Titan)](self-detonate-steel-watcher-titan.md). For the action that primes this explosion, see [Self-Detonation Protocol](self-detonation-protocol.md). For the condition that indicates a primed explosion, see [Detonation Impending! (condition)](https://bg3.wiki/wiki/Detonation_Impending!_(condition)).

**Self-Detonate** is a free action used by [Steel Watchers](../../creatures/steel-watcher-creature.md) and [Hellfire Watchers](https://bg3.wiki/wiki/Hellfire_Watchers). This ability is triggered when the the Steel Watcher is destroyed, causing it to explode and deal heavy [Fire](../../core-rules/damage-types/fire.md) damage that ignores resistances and immunities. It can also be triggered through [Self-Detonation Protocol](self-detonation-protocol.md) after a one round delay.

## Description

Explode in a burst of raging hellfire - eliminate all nearby wrongdoers.

Hellfire ignores [Resistance](../../core-rules/resistances.md) and [Immunity](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage.

## Properties

Damage: 30~744d12 + 26 [Fire](../../core-rules/damage-types/fire.md)

- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 5 m (17 ft) Radius

## Technical details

UID

`Projectile_SteelWatcher_Biped_SelfDestructExplosion`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), ImmediateCast, [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## How to learn

Used by creatures: [Steel Watcher (creature)](../../creatures/steel-watcher-creature.md) and [Hellfire Watcher](../../creatures/hellfire-watcher.md)

## Notes

- Although the tooltip indicates this ability is a class action, it functions as a free action - in line with that of a [Steel Watcher Titan's](../../creatures/steel-watcher-titan.md) similar functioning [Self-Detonate (Steel Watcher Titan)](self-detonate-steel-watcher-titan.md), due to it being triggered by a game script.

## Bugs

- Despite the tooltip stating the explosion ignores resistance to [Fire](../../core-rules/damage-types/fire.md) damage, only when used by Hellfire Watchers is this the case.
- Combat logs show no record of a DEX saving throw. Characters with [Evasion](../passive/evasion.md) appear to always take half damage; characters without a comparable passive take full damage (subject to resistance). Resistance and evasion can stack for quarter damage for normal Steel Watchers only. Reactions such as [Shield Master: Block](../passive/shield-master-block.md) will never trigger.
