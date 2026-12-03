---
id: leaping-static
title_en: Leaping Static
section: features/actions
source_url: https://bg3.wiki/wiki/Leaping_Static
source_revision: 420257
source_lastmod: '2026-11-28T13:27:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Class actions
- Dexterity saving throws
- Sources of Lightning damage
- Reactions
- Legendary actions
uids:
- Projectile_ChainStaticBolt
- Projectile_ChainStaticBolt_Explosion
- Interrupt_ChainStaticBolt_Automaton
properties:
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'Targets: Attacker and up to 3 other enemies within 6 m (20 ft) of it'
  - 'Recharge: Per turn'
---

# Leaping Static

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Leaping Static** is a legendary reaction available to the [Bernard](../../creatures/bernard.md) in Honour mode, which retaliates against attackers with a bolt of lightning that can chain between targets.

## Description

Strike an attacker with lightning, dealing 3d8 [Lightning](../../core-rules/damage-types/lightning.md). Three more bolts will leap from the target, electrifying as many as three other characters within 6 m (20 ft).

## Properties

Damage: 3~243d8 [Lightning](../../core-rules/damage-types/lightning.md)

- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - Targets: Attacker and up to 3 other enemies within 6 m (20 ft) of it
  - Recharge: Per turn

## Technical details

UIDs

`Projectile_ChainStaticBolt`

Action triggered by reaction

`Projectile_ChainStaticBolt_Explosion`

Chained bolt created by the action

`Interrupt_ChainStaticBolt_Automaton`

Reaction which triggers the action

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md)

## How to learn

Used by creatures: [Bernard](../../creatures/bernard.md)
