---
id: legendary-action-beguiling-rebuke
title_en: 'Legendary Action: Beguiling Rebuke'
section: features/passive
source_url: https://bg3.wiki/wiki/Legendary_Action:_Beguiling_Rebuke
source_revision: 432739
source_lastmod: '2026-11-28T13:26:15Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Bugs
- Passive features
uids:
- LegendaryAction_LOW_Raphael
---

# Legendary Action: Beguiling Rebuke

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Legendary Action: Beguiling Rebuke** is a [passive feature](../../core-rules/passive-feature.md) available to [Raphael](../../creatures/raphael.md) while he is *not* in his [Fiendish Ascension](../actions/fiendish-ascension.md) form. It lets him expend a legendary action to use [Beguiling Rebuke](../../spells/level-6/beguiling-rebuke.md), after he or his allies are attacked.

## Description

[Beguile](../../conditions/beguiled.md) your attacker and its nearby allies, possibly preventing them from attacking you again.

Cambions ascended by this cascade deal Hellfire damage, which ignores [Resistance](../../core-rules/resistances.md) and [Immunity](../../core-rules/resistances.md) to Fire damage.*[See: Bugs]*

Legendary Actions restore at the start of each round.

## Technical details

UID

`LegendaryAction_LOW_Raphael`

Stats functor context: `OnRound`

## Condition: Legendary Action: Beguiling Rebuke

**[Legendary Action: Beguiling Rebuke](../../conditions/legendary-action-beguiling-rebuke-condition.md)**

- Raphael can spend a Legendary Action to immediately [Beguile](../../spells/level-6/beguiling-rebuke.md) a hostile creature and its allies after being attacked.

## How to learn

Used by creatures:

- [Raphael](../../creatures/raphael.md)

## Notes

- Raphael can spend a Legendary Action to immediately [Beguile](../../spells/level-6/beguiling-rebuke.md) a hostile creature and its allies after being attacked.
- Raphael may use this Legendary Action as many times per round as there are [Soul Pillars](../../world/pillar-of-souls.md) standing at the start of the round.

## Bugs

- [Beguiled](../../conditions/beguiled.md) lacks the proper [Charmed status group](../../conditions/technical/charmed-status-group.md), and as such will not be removed or prevented by typical means.
- The extra description in this passive appears to be misplaced, as it has no relevance in this case.
