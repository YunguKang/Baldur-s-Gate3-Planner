---
id: legendary-action-wretched-growth
title_en: 'Legendary Action: Wretched Growth'
section: features/passive
source_url: https://bg3.wiki/wiki/Legendary_Action:_Wretched_Growth
source_revision: 446454
source_lastmod: '2026-11-28T13:26:50Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Honour mode
- Passive features
uids:
- LegendaryAction_ShamblingMound_OverwhelmingGrowth
---

# Legendary Action: Wretched Growth

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Legendary Action: Wretched Growth** is a unique [passive feature](../../core-rules/passive-feature.md) available to the [Shadow-Cursed Shambling Mound](../../creatures/shadow-cursed-shambling-mound.md). It allows the creature to gain [Legendary Action: Wretched Growth](../../conditions/legendary-action-wretched-growth-condition.md) during combat, causing any enemies within 5 m (17 ft) to be inflicted with [Wretched Growth](../../conditions/wretched-growth.md).

## Description

If a creature ends its turn within 5 m (17 ft) of the Shambling Mound, it will take 3d10 [Necrotic](../../core-rules/damage-types/necrotic.md) damage and Shadow-Cursed Vines will grow at its feet, possibly [Entangling](../../conditions/shadow-cursed-vines-condition.md) it.

Legendary Actions restore at the start of each round.

## Technical details

UID

`LegendaryAction_ShamblingMound_OverwhelmingGrowth`

Stats functor context: `OnCombatStarted`

## Condition: Legendary Action: Wretched Growth

**[Legendary Action: Wretched Growth](../../conditions/legendary-action-wretched-growth-condition.md)**

- If a creature ends its turn within 5 m (17 ft) of the Shambling Mound, it will take 3d10 [Necrotic](../../core-rules/damage-types/necrotic.md) damage and [Shadow-Cursed Vines](../../core-rules/surfaces/shadow-cursed-vines.md) will grow at its feet, possibly [Entangling](../../conditions/shadow-cursed-vines-condition.md) it.

## Condition: Wretched Growth

**[Wretched Growth](../../conditions/wretched-growth.md)**

- Affected entity will take 3d10 [Necrotic](../../core-rules/damage-types/necrotic.md) damage and possibly become [Entangled](../../conditions/shadow-cursed-vines-condition.md) by [Shadow-Cursed Vines](../../core-rules/surfaces/shadow-cursed-vines.md) if it ends its turn within 5 m (17 ft) of the Shambling Mound.
- On a successful [DC](../../core-rules/dice-rolls.md) 16 [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md), the [Necrotic](../../core-rules/damage-types/necrotic.md) damage is halved.

## Area: Shadow-Cursed Vines

**[Shadow-Cursed Vines](../../core-rules/surfaces/shadow-cursed-vines.md)**Duration: 2 turnsAoE: 1.5 m (5 ft) Radius The vines deal 1d4 [Necrotic](../../core-rules/damage-types/necrotic.md) damage per turn, are [Difficult Terrain](../../conditions/difficult-terrain-vines.md), and can [Entangle](../../conditions/shadow-cursed-vines-condition.md) creatures. Type: [Surface](../../core-rules/areas.md) Condition: Shadow-Cursed Vines **[Shadow-Cursed Vines](../../conditions/shadow-cursed-vines-condition.md)**Duration: 1 turn[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12) • Affected entity can't move and takes 1d4 [Necrotic](../../core-rules/damage-types/necrotic.md)[DRS](../../core-rules/damage-mechanics.md) damage per turn. [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md), while its Attack Rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md). Condition: Difficult Terrain: Vines **[Difficult Terrain: Vines](../../conditions/difficult-terrain-vines.md)**Duration: Whilst on surface • [Movement speed](../../core-rules/resources.md) halved.

## How to learn

Used by creatures:

- [Shadow-Cursed Shambling Mound](../../creatures/shadow-cursed-shambling-mound.md)

## Brief preview

Creatures ending their turn within 5 m (17 ft) will take 3d10 [Necrotic](../../core-rules/damage-types/necrotic.md) damage and [Cursed Vines](../../core-rules/surfaces/shadow-cursed-vines.md) will grow at their feet.
