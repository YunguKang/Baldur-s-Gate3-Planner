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

This page is about content exclusive to [Honour mode](https://bg3.wiki/wiki/Honour_mode).

**Leaping Static** is a legendary reaction available to the [Bernard](https://bg3.wiki/wiki/Bernard) in Honour mode, which retaliates against attackers with a bolt of lightning that can chain between targets.

## Description

Strike an attacker with lightning, dealing 3d8 [Lightning](https://bg3.wiki/wiki/Lightning). Three more bolts will leap from the target, electrifying as many as three other characters within 6 m (20 ft).

## Properties

Damage: 3~243d8 [Lightning](https://bg3.wiki/wiki/Lightning)

- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Targets still take half damage.)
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

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag))

## How to learn

Used by creatures: [Bernard](https://bg3.wiki/wiki/Bernard)
