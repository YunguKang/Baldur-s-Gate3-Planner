---
id: goal-score
title_en: Goal Score
section: core-rules
source_url: https://bg3.wiki/wiki/Goal_Score
source_revision: 425663
source_lastmod: '2026-11-25T16:26:56Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Approval system
- Gameplay mechanics
---

# Goal Score

|  | This page is in the process of being constructed or reformatted. You are welcome to contribute as well.<br>Last edited on 2026-09-13. If multiple days have passed since, this template should be removed. |
|---|---|

The Goal Score is a special mechanic exclusive to [Gale](../creatures/gale.md)

## Overview

The Goal Score is comprised of two linked integer values:

- **Death Score** – Gale's resolve to sacrifice himself at the end of [Act Two](../quests/acts/act-two.md) or [Act Three](../quests/acts/act-three.md) using his [Netherese Orb Blast](../features/actions/netherese-orb-blast.md)
- **Crown Score** – Gale's desire to recover the [Crown of Karsus](../items/other/crown-of-karsus.md) and reforge it to become the [God of Ambition](../creatures/gale.md)

This mechanic is not outcome determinative[*verify*]. It is entirely possible for Gale to survive to the end of the game, and either leave the Crown of Karsus in the [River Chionthar](../locations/river-chionthar.md), where it falls after defeating the [Netherbrain](../creatures/the-netherbrain.md), or return it to [Mystra](../creatures/mystra.md). It simply sets him on a path which the player can divert him from, and governs how hard it will be to do so.

## Mechanics

Upon recruitment, Gale's Death and Crown scores initialize at 0 and 3 respectively.[1] Each score sets flags at values of 1, 3, and 6:

- Death
  - 1 – `ORI_Gale_State_WillingToDie`
  - 3 – `ORI_Gale_State_ReadyToDie`
  - 6 – `ORI_Gale_State_EagerToDie`
- Crown
  - 1 – `ORI_Gale_State_WillingForCrown`
  - 3 – `ORI_Gale_State_SwayedTowardsCrown`
  - 6 – `ORI_Gale_State_EagerForCrown`

Dialogue choices throughout the game can sway Gale towards or away from either goal:

- **Pushing Away:** Selecting a dialogue option that discourages a specific goal decrements that goal's score by 1
- **Pushing Toward:** Selecting an option that encourages a specific goal increments that goal's score by 1 *and* decrements the opposing score by 1

Because an increase in one variable forces a decrease in the other, it is impossible to set a higher flag than *willing* in both scores simultaneously. Flags are set when the associated score reaches their threshold value, and cleared if the score drops below it. Flags are cumulative: i.e., a check for *Ready to die* is satisfied by *Eager to die*

## Notes and references

1. ↑ Gale starts with a non-zero crown score despite him possessing no knowledge of the Crown's existence at that stage.
