---
id: volatile-cluster
title_en: Volatile Cluster
section: features/actions
source_url: https://bg3.wiki/wiki/Volatile_Cluster
source_revision: 414456
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Actions
- Sources of Bludgeoning damage
- Item summoning actions
uids:
- Projectile_MineCluster_Orthon
- Projectile_MineCluster_Orthon_Hardcore
properties:
  Cost: Action
  'Damage: 4~10': 2d4 + 2 Bludgeoning
  Details:
  - Attack Roll
  - 'Range: 14 m (47 ft)'
  - 'Recharge: Per turn'
---

# Volatile Cluster

**Volatile Cluster** is a class action available to [Yurgir](../../creatures/yurgir.md) that allows him to toss [Orthonic Handbombs](../../items/consumables/orthonic-handbomb.md) at enemies and knock them Prone.

## Description

Toss a cluster of 3 bombs that can possibly knock nearby creatures [Prone](../../conditions/prone.md).

Each bomb will explode in a [Fiendish Flameblast](fiendish-flameblast.md)

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~10**: 2d4 + 2 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 14 m (47 ft)
  - Recharge: Per turn

## Technical details

UIDs

`Projectile_MineCluster_Orthon`

Normal version

`Projectile_MineCluster_Orthon_Hardcore`

Tactician and above version

## Item: Orthonic Handbomb

**[Orthonic Handbomb](../../items/consumables/orthonic-handbomb.md)** (3x)

**Effect** ([Action](../../core-rules/resources.md))

- [Throw](throw.md) a bomb that explodes on impact

**Properties**

- [Grenade](../../items/consumables/grenades.md)
- Price: 16 gp
- Weight: 0.3 kg (0.6 lb)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Yurgir](../../creatures/yurgir.md)

## Notes

- On Tactician difficulty, this ability throws 4 bombs instead of 3.
