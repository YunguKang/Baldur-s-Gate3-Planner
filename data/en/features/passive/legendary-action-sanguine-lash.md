---
id: legendary-action-sanguine-lash
title_en: 'Legendary Action: Sanguine Lash'
section: features/passive
source_url: https://bg3.wiki/wiki/Legendary_Action:_Sanguine_Lash
source_revision: 438071
source_lastmod: '2026-11-28T13:26:10Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Passive features
uids:
- LegendaryAction_LOW_BloodSwipe_Orin
---

# Legendary Action: Sanguine Lash

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Legendary Action: Sanguine Lash** is a [passive feature](../../core-rules/passive-feature.md) available to [Orin](../../creatures/orin.md), that lets her use [Sanguine Lash](../actions/sanguine-lash.md) after being attacked, or places [Bhaal's Edict](../../conditions/bhaals-edict-condition.md) on a creature if she does not. Although the in-game text does not mention it, Orin will only activate this attack against foes who hit her with *melee* attacks.

## Description

Once per round, Orin can use her Legendary Action to [Sanguine Lash](../actions/sanguine-lash.md) after being attacked.

If Orin does not use her Legendary Action in a round and is not dueling her opponent alone, [Bhaal's Edict](../../conditions/bhaals-edict-condition.md) is placed on a creature.

Legendary Actions restore at the start of each round.

## Technical details

UID

`LegendaryAction_LOW_BloodSwipe_Orin`

Stats functor context: `OnCombatStarted`, `OnRound`

## Condition: Legendary Action: Sanguine Lash

**[Legendary Action: Sanguine Lash](../../conditions/legendary-action-sanguine-lash-condition.md)**

- Orin can use [Sanguine Lash](../actions/sanguine-lash.md) after being attacked.
- If Orin does not use her Legendary Action in a round, [Bhaal's Edict](../../conditions/bhaals-edict-condition.md) is placed on a creature.

## How to learn

Used by creatures:

- [Orin](../../creatures/orin.md)

## Notes

- Although the text does not mention it, Orin will only activate this attack against foes who hit her with *melee* attacks.
- The party should be wary of standing too near the edge of the abyss, as this attack can potentially send multiple party members to their deaths.
