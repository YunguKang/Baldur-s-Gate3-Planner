---
id: legendary-action-sublimation
title_en: 'Legendary Action: Sublimation'
section: features/passive
source_url: https://bg3.wiki/wiki/Legendary_Action:_Sublimation
source_revision: 432765
source_lastmod: '2026-11-28T13:26:23Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Passive features
uids:
- LegendaryAction_MidasWrath_TollCollector
---

# Legendary Action: Sublimation

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Legendary Action: Sublimation** is a [passive feature](../../core-rules/passive-feature.md) used by [Gerringothe Thorm](../../creatures/gerringothe-thorm.md) on [Honour Mode](../../core-rules/difficulty.md). After losing a piece of armour, Gerringothe can use a [Legendary action](../honour-mode/legendary-actions.md) to try to [Sublimate](../actions/sublimation.md) a foe. A creature that fails its save against this effect cannot move or take actions, bonus actions, or reactions.

## Description

Once per round, if she loses a piece of armour, Gerringothe Thorm can spend a Legendary Action to try and turn her enemies into gold, incapacitating them for 4 turns.

## Technical details

UID

`LegendaryAction_MidasWrath_TollCollector`

Stats functor context: `OnCombatStarted`, `OnRound`

## Condition: Legendary Action: Sublimation

**[Legendary Action: Sublimation](../../conditions/legendary-action-sublimation-condition.md)**

- When she loses a piece of armour, Gerringothe Thorm can try to [Sublimate](../actions/sublimation.md) her foes - turning them into [gold](../../conditions/turned-to-gold.md).

## How to learn

Used by creatures:

- [Gerringothe Thorm](../../creatures/gerringothe-thorm.md)

## Notes

- Sublimation does not instantly kill the target, as the tool-tip claims, but instead renders them [Incapacitated](../../conditions/incapacitated-condition.md).
- Gerringothe may use her legendary action as many times per round as pieces of armour are destroyed.
