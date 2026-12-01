---
id: turn-based-mode
title_en: Turn-based mode
section: core-rules
source_url: https://bg3.wiki/wiki/Turn-based_mode
source_revision: 439287
source_lastmod: '2026-11-16T22:37:09Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# Turn-based mode

**Turn-based mode** is one of the two gameplay modes in *Baldur's Gate 3*, in which time passes in **turns** and **rounds**, as opposed to **real-time mode**, where events occur in real-time. Story events and cutscenes could be considered a third gameplay mode, in which nether turn-based nor real-time action are possible; it could also be considered not a mode at all, but outside of normal gameplay.

Each round, the game cycles through each participating creature's turn, during which each creature may [move](https://bg3.wiki/wiki/Movement_speed) or take [actions](actions.md). One round passes when all creatures complete their turn.

## Overview

Turn-based mode activates automatically at the start of combat, and when certain traps or hazardous environmental effects are triggered. It automatically toggles off when combat ends, or when conditions which trigger it end.[*verify*]

The player can toggle turn-based mode on and off outside of combat. In some instances, it ends automatically despite having been toggled on by the player.[*verify*]

If a party member partaking in combat moves far enough away, the player can *flee combat* with that character, which ends turn-based mode for them, while others remain in combat.

Entering turn-based mode by any means freezes events for all creatures and objects in combat-range proximity of the character(s) it is activated with, while events continue as normal outside of this range.

Entering dialogue does *not* toggle on turn-based mode, allowing real-time events to continue occurring in the vicinity. However, if the player switches to a party member who's not part of the dialogue, they can toggle on turn-based mode explicitly. During certain special dialogues, the game doesn't allow this, displaying the text: "There's an interesting conversation nearby."[*verify*][1]

### Turn order

Upon entering combat, each creature in the vicinity makes a d4 + [Dexterity](abilities/dexterity.md) modifier roll and enters turn-based mode. This is called [rolling for initiative](initiative.md). Once combat begins, any creature which then approaches and enters the combat zone also enters turn-based mode and rolls for initiative, regardless of their faction or whether or not they actually participate.

Each round, the game cycles through the turns of all participating creatures in descending order of their initiative.

#### Simultaneous turns

Allied creatures usually take their turns at the same time when they are in close proximity to each other *and* are directly adjacent to each other in the turn order. Up to a maximum of 10 creatures may take their turns interchangeably in this way. However, summoned creatures which are not controlled by their summoner are not considered allies, and thus do not get to take their turns at the same time as their summoner.

### Surprise rounds

If an attacked creature is unaware of their attacker at the start of combat – such as if the attacker is [hidden](../features/actions/hide.md) – the first round of combat is declared a *surprise round*, and the attacked creature is [Surprised](../conditions/surprised.md). This rule is sidestepped in certain (usually plot-related) cases, either always giving enemies surprise, or almost always giving party members surprise.[2] Such instances frequently display the words "story event" on screen.[3]

Surprised creatures retain the [Surprised](../conditions/surprised.md) condition for the entirety of the first round, and cannot take actions or [reactions](reactions.md) until the start of the second round.[4]

Creatures with the [Alert](https://bg3.wiki/wiki/Alert) feature or [Feral Instinct](https://bg3.wiki/wiki/Feral_Instinct) feature cannot be surprised. The [Elixir of Vigilance](https://bg3.wiki/wiki/Elixir_of_Vigilance) also gives temporary immunity to being surprised.

## Action economy

> See also: [Actions](actions.md) and [Resources](resources.md)

When taking their turns, creatures are able to move a distance up to their movement speed[5], and can expend their available resources to take actions.

Actions are generally taken in order to deal [damage](damage.md) or inflict harmful [conditions](conditions.md), but they can also be taken to [heal](healing.md) or otherwise aid allies.

Most actions require the acting creature to expend one of three resources:

- Action
- Bonus action
- Reaction

By default, a creature has 1 charge each of these three resources which always recharge at the start of their turn. However, additional resources can also be acquired through [various means](https://bg3.wiki/wiki/List_of_sources_of_additional_resources).

### Reactions

Reactions are a form of action that can be taken by creatures as a response to certain triggers, including on the turns of *other* creatures. These often require the acting creature to spend a Reaction charge.

## Notes and references

1. ↑ In what may be considered an exploit, this limitation can be bypassed by initiating combat. A known example is the tribunal dialogue with [Sarevok Anchev](https://bg3.wiki/wiki/Sarevok_Anchev). During [Impress the Murder Tribunal](https://bg3.wiki/wiki/Impress_the_Murder_Tribunal), when Sarevok summons a murder victim's ghost, the player can switch to a different party member, and try to steal from or attack the ghost to force turn-based mode.
2. ↑ Certain [feats](../feats/feats.md), passives, and items prevent surprise.
3. ↑ [Certain combat encounters](https://bg3.wiki/wiki/Surprise_(game_mechanic)#List_of_encounters_with_surprised_participants) are rigged to always Surprise either the player's party or the enemy party when the proper conditions are met.
4. ↑ While surprised creatures are unable to take actions, some can warn nearby allies, preventing them from becoming surprised too.
5. ↑ [Movement speed](resources.md) can be modified by a wide variety of circumstances such as [areas](areas.md), [class](https://bg3.wiki/wiki/Class) features, [feats](../feats/feats.md), [items](https://bg3.wiki/wiki/List_of_magic_items), [races](https://bg3.wiki/wiki/Race), and [spells](../spells/spells.md).
