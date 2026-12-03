---
id: legendary-action-fanatic-retaliation
title_en: 'Legendary Action: Fanatic Retaliation'
section: features/passive
source_url: https://bg3.wiki/wiki/Legendary_Action:_Fanatic_Retaliation
source_revision: 432746
source_lastmod: '2026-11-28T13:26:46Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Passive features
uids:
- LegendaryAction_SCL_Drider_PsionicVengeance
---

# Legendary Action: Fanatic Retaliation

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Legendary Action: Fanatic Retaliation** is a [passive feature](../../core-rules/passive-feature.md) available to [Kar'niss](../../creatures/karniss.md) in Honour mode, which lets him use the legendary action [Fanatic Retaliation](../../spells/level-3/fanatic-retaliation.md) immediately after one of his spindleweb fanatics is killed. He will target the killer.

## Description

Once per round when a [Spindleweb Fanatic](../../conditions/spindleweb-fanatic.md) is killed, Kar'niss can use a Legendary Action to possibly deal 6d10 [Psychic](../../core-rules/damage-types/psychic.md) and [Silence](../../conditions/silenced.md) the attacker.

Legendary Actions restore at the start of each round.

## Technical details

UID

`LegendaryAction_SCL_Drider_PsionicVengeance`

Stats functor context: `OnCombatStarted`, `OnRound`

## Condition: Legendary Action: Fanatic Retaliation

**[Legendary Action: Fanatic Retaliation](../../conditions/legendary-action-fanatic-retaliation-condition.md)**

- When an enemy kills a [Spindleweb Fanatic](../../conditions/spindleweb-fanatic.md), Kar'niss will immediately [Retaliate](../../spells/level-3/fanatic-retaliation.md) against the attacker.

## How to learn

Used by creatures:

- [Kar'niss](../../creatures/karniss.md)
