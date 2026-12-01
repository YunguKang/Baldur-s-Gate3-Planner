---
id: experience
title_en: Experience
section: core-rules
source_url: https://bg3.wiki/wiki/Experience
source_revision: 440252
source_lastmod: '2026-11-25T20:32:23Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
uids:
- 40806669-8c6b-4068-8bc4-07e4981bb020
- c83d6caa-c5c3-4356-b55c-8d634535976c
- c1d87aaa-7548-44da-b9dd-d17b027a3885
- 810b5510-6748-4c8e-bef0-d990880ed1dd
- 4ee02692-eb98-43a6-803f-2da645364568
- 206b753f-bc3b-46af-98b9-0c711d98c678
- 484393d9-eb7b-4b3b-b69b-5fdbfa940403
- 4c4c1c60-3362-4e84-84ad-ae1a140b17ee
- be4218ef-3a29-4fbf-911a-255ee71d2b35
- 1e2436a8-309e-4c8f-b77a-a6b1e4889fd9
- 85d04f48-87c7-45e0-83c5-fdd5b11465df
- d28b13b0-e0c0-4b5c-b166-ff17e50322cf
- fae81b0d-9561-41c4-b71a-883272cfd3da
- bbac01c1-eddd-416a-837b-317944d09413
- 85e62526-1d6d-4efb-8897-c602e530e7bf
- ce7f8aea-6f9a-49b8-a3dd-7fb12d2eb745
- 7aa9ef5d-b431-4a94-85d9-a68d915d3b64
- 67439439-7cba-4077-81e8-3224086fc6f7
- 0ccb6004-47e8-4356-9299-2f69fdfcb13d
- 436a9e5d-2102-4048-964d-2055a295e73e
- 86b0c895-49cd-4152-9b1e-dc2acd224025
- 572cc0bc-ecf3-4a85-84be-10bdd2d60f3b
- 90f636c0-2d85-46d8-9760-30b57c664f4b
---

# Experience

|  | This topic has a [community guide](https://bg3.wiki/wiki/Guide:Experience). |
|---|---|

Experience

(commonly abbreviated

exp.

or

xp

) is a unit of measurement used to quantify the progression of

player characters

and their

companions

through the game.

## Overview

Player characters start the game with 0 experience and can gain up to 100,000 experience, which is the amount required to reach [level](character-level.md) 12, while companions may join the party with varying amounts of experience.[1] Experience is rewarded for defeating or successfully avoiding conflict with [creatures](creatures.md), discovering [locations](https://bg3.wiki/wiki/List_of_locations), completing [quests](../quests/quests.md) and succeeding [background](../backgrounds/backgrounds.md) goals. When player characters and their companions receive enough experience, they level up[2][3], improving certain [statistics](creatures.md) and allowing to further specialize them.

## Character Experience

All characters start the game with 0 experience and gain [levels](character-level.md) when they receive enough to advance. After gaining 100,000 experience, they reach level 12 and no further experience is gained.

The experience accumulated at each level and the experience required to reach the next level is described in the following table:

| Character Level | Cumulative XP | XP for next level | Change from previous |
|---|---|---|---|
| 1 | 0 | 300 |  |
| 2 | 300 | 600 | 200% |
| 3 | 900 | 1,800 | 300% |
| 4 | 2,700 | 3,800 | 211% |
| 5 | 6,500 | 6,500 | 171% |
| 6 | 13,000 | 8,000 | 123% |
| 7 | 21,000 | 9,000 | 113% |
| 8 | 30,000 | 12,000 | 133% |
| 9 | 42,000 | 14,000 | 117% |
| 10 | 56,000 | 20,000 | 143% |
| 11 | 76,000 | 24,000 | 120% |
| 12 | 100,000 | N/A | N/A |

When gaining experience, it is usually earned by all [companions](../characters/companions.md) who have joined the party, whether they are in the active party roster or at the [campsite](../locations/campsite.md). The only exception is when a character succeeds with a [background](../backgrounds/backgrounds.md) goal, in which case only that character earns the experience.[4]

When companions join the party, their experience is set to equal that of the main character. If the player's main character has more experience than one or more party members, the player can usually remove them from the party and add them back. Conversely, this can make a companion lose any extra experience, though they will retain any resulting level-up.

Experience rewards are never visible in the user interface in advance. After achieving a task that rewards experience, the game briefly show the amount of experience earned by the characters above their heads, and also adds it to the Combat Log.

## Experience Sources

### Defeating Creatures

The amount of experience rewarded for defeating a [creature](creatures.md) is determined by:

1. the largest number between the creature level and the [area level](https://bg3.wiki/wiki/Area_level) where the creature is defeated
2. the reward category assigned to the creature

There are 7 reward categories, which are are not visible anywhere in the user interface. From least to most rewarding:

- Zero (UUID `40806669-8c6b-4068-8bc4-07e4981bb020`)
- Civilian (UUID `c83d6caa-c5c3-4356-b55c-8d634535976c`)
- Pack (UUID `c1d87aaa-7548-44da-b9dd-d17b027a3885`)
- Combatant (UUID `810b5510-6748-4c8e-bef0-d990880ed1dd`)
- Elite (UUID `4ee02692-eb98-43a6-803f-2da645364568`)
- Miniboss (UUID `206b753f-bc3b-46af-98b9-0c711d98c678`)
- Boss (UUID `484393d9-eb7b-4b3b-b69b-5fdbfa940403`)

All the creatures start with the base reward category "Combatant". Every creature can then be overridden to another category, either downgraded to "Pack", "Civilian" or "Zero", or upgraded to "Elite", "Miniboss" or "Boss". For example, the level 1 [Imp](https://bg3.wiki/wiki/Imp) creature in the [Nautiloid](https://bg3.wiki/wiki/Nautiloid) has no specific reward category, and the type to which it belongs ([Fiends](https://bg3.wiki/wiki/Fiend)) neither, so its reward category stays "Combatant". By contrast, most [Humanoid](https://bg3.wiki/wiki/Humanoid) commoners are downgraded to "Civilian", children are downgraded to "Zero", and important enemies are upgraded to "Miniboss" and "Boss".

Defeating "Zero" and "Civilian" creatures grants respectively 0 and 1 experience at any level. "Pack" creatures are the next weakest category and will provide much less experience than "Boss" creatures. For example, [Nere](https://bg3.wiki/wiki/Nere) is a level 5 "Elite" creature, so defeating him rewards 90 experience. His minions are level 5 "Combatant" creatures, so defeating them rewards 75 experience each. Creatures of level 13 and above provide the same experience as a level 12 creature.

If the creature level is lower than the area level, then the game uses the area level instead of the creature level to choose the reward. For example, when defeating a level 1 "Combatant" [Goblin](https://bg3.wiki/wiki/Goblin) creature in the level 3 [Blighted Village](https://bg3.wiki/wiki/Blighted_Village) area, the game will use the area level and consider the creature to be a level 3 "Combatant". So it will grant 20 experience. When defeating a level 1 "Pack" [Shadow-Cursed Raven](https://bg3.wiki/wiki/Shadow-Cursed_Raven) creature in the level 5 [Ruined Battlefield](https://bg3.wiki/wiki/Ruined_Battlefield), the game will consider the creature to be a level 5 "Pack". So it will grant 40 experience.

Killing a creature will reward no experience if the player already resolved the encounter without fighting. For instance, if the player peacefully talks their way out of an encounter, they will gain the same experience as if they had killed the creatures. Killing them afterwards will not earn the player any more experience. This is to prevent the player from doubling-up on experience. When resolving the encounter peacefully, the player character gets experience for the creature they interacted with and for all nearby creatures who would normally join the fight if the player character decided to attack. For example, when entering the [Crèche Y'llek](https://bg3.wiki/wiki/Cr%C3%A8che_Y'llek) and attacking [Far'aag](https://bg3.wiki/wiki/Far'aag), the 3 other [NPCs](non-player-characters.md) in the room join the fight. Killing them grants 75 each, since they are level 5 "Combatant" creatures, for a total of 300 experience. Instead of attacking, the player character can persuade Far'aag to let them pass, which also rewards the party with 300 experience. Killing the 4 NPCs afterwards grants 0 experience.

In many occurrences during the game, the player character has the possibility to side with a creature for the purpose of succeeding a quest, then kill them afterwards. In doing so they effectively gain the experience from succeeding the quest and the experience from defeating the creature. For example, the player character can side with [Nere](https://bg3.wiki/wiki/Nere) for the purpose of succeeding [Free True Soul Nere](https://bg3.wiki/wiki/Free_True_Soul_Nere), then kill him and his minions afterwards to obtain the maximum of experience as possible (in addition of obtaining both the quest rewards and his items).

Examining a creature does not provide its reward category. While this prevents the player from determining the precise amount of experience it will reward, they can approximate it using the creature's level, visible in the "**Examine**" window or while hovering the creature. The area level is not provided in the user interface either.

The experience granted by each level and each reward category is described in the following table:

| Creature level or area level [5] | Zero | Civilian | Pack | Combatant | Elite | Miniboss | Boss |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1 | 3 | 10 | 15 | 20 | 30 |
| 2 | 0 | 1 | 5 | 15 | 25 | 40 | 75 |
| 3 | 0 | 1 | 10 | 20 | 40 | 50 | 100 |
| 4 | 0 | 1 | 20 | 40 | 75 | 100 | 150 |
| 5 | 0 | 1 | 40 | 75 | 90 | 150 | 250 |
| 6 | 0 | 1 | 50 | 90 | 150 | 230 | 320 |
| 7 | 0 | 1 | 60 | 110 | 180 | 280 | 400 |
| 8 | 0 | 1 | 75 | 140 | 220 | 350 | 500 |
| 9 | 0 | 1 | 110 | 200 | 315 | 500 | 700 |
| 10 | 0 | 1 | 135 | 250 | 400 | 640 | 875 |
| 11 | 0 | 1 | 170 | 320 | 510 | 800 | 1,120 |
| 12+ | 0 | 1 | 210 | 400 | 640 | 1,000 | 1,400 |

The category "Zero" is actually the most used category in the game, it is assigned to 82 creatures.

The following table shows how many times each reward category is used in the game:

|  | Zero | Civilian | Pack | Combatant | Elite | Miniboss | Boss |
|---|---|---|---|---|---|---|---|
| Creatures | 82 | 21 | 36 | 47 | 26 | 15 | 12 |

### Discovering Locations

When entering some [locations](https://bg3.wiki/wiki/List_of_locations) for the first time, the party will be rewarded with experience. There are 65 such locations in the game.

The amount of experience rewarded for discovering locations (internally referenced as "Exploration Reward") is determined by:

1. the main [character level](character-level.md)
2. the reward category assigned to the area

Discovering locations is the only source of experience that scales with the main [character level](character-level.md). As a result, if in multiplayer mode while playing on-line, the amount of experience granted for visiting an area can be different from one player to another, depending on when their characters visit the area for the first time. However, in single-player mode, the area's level bracket for exploration XP is calculated based on the average level of active party members, rounded up (e.g., an active party consisting of a level 10 main character and a level 11 companion awards XP at the level 11 tier, while with a party of four, where main PC is level 3 and the other three companions are level 2, exploration XP is awarded at level 2).[6][*verify*]

There are 4 reward categories, which are not visible anywhere in the user interface. From less to most rewarding:

- Small (UUID `4c4c1c60-3362-4e84-84ad-ae1a140b17ee`)
- Medium (UUID `be4218ef-3a29-4fbf-911a-255ee71d2b35`)
- Big (UUID `1e2436a8-309e-4c8f-b77a-a6b1e4889fd9`)
- LevelBoost (UUID `85d04f48-87c7-45e0-83c5-fdd5b11465df`)

Since the amount of experience granted for visiting an area is based on the main character level, the reward can differ from one player to another, depending of when each player's character visits the area for the first time, although in single player mode it is determined by average active party level.[6] So for example, when discovering [Crèche Y'llek](https://bg3.wiki/wiki/Cr%C3%A8che_Y'llek), which is a "Big" area, it will grant 120 experience if the main character is level 4, 240 experience if they are level 5, 280 experience if they are level 6 and 300 experience if they are level 7.

To maximize the experience reward, it is advisable to level up characters before discovering a location. For example, in the case of Crèche Y'llek, the difference between going there at level 4 and going there at level 5 is 120 experience. So if characters are close to level 5, the player might consider turning them back and looking for other sources of experience, then come back to discover the Crèche once they are level 5. On the other hand, the difference between going there at level 6 and going there at level 7 is only 20 experience, so one might consider such efforts as not worthwhile.

The experience granted by each level and each reward category is described in the following table:

| Main character level | Small | Medium | Big | LevelBoost |
|---|---|---|---|---|
| 1 | 5 | 10 | 15 | 100 |
| 2 | 10 | 20 | 30 | 200 |
| 3 | 30 | 60 | 90 | 300 |
| 4 | 40 | 75 | 120 | 500 |
| 5 | 80 | 150 | 240 | 1,000 |
| 6 | 95 | 180 | 280 | 1,100 |
| 7 | 115 | 210 | 300 | 1,200 |
| 8 | 150 | 275 | 370 | 1,500 |
| 9 | 210 | 400 | 530 | 2,000 |
| 10 | 260 | 500 | 660 | 2,400 |
| 11 | 330 | 630 | 850 | 3,400 |
| 12 | 420 | 780 | 1,000 | 5,000 |

The category "LevelBoost" is actually never used in the game, and the category "Small" is the most used one, it is assigned to 39 areas.

The following table shows how many times each reward category is used in the game:

|  | Small | Medium | Big | LevelBoost |
|---|---|---|---|---|
| Areas | 39 | 15 | 11 | 0 |

### Completing Quests Steps

The [quests](../quests/quests.md) on themselves do not grant experience on completion, but their steps do. All the quests are divided into objectives, which themselves are divided into steps (internally referenced as "QuestStep"). Each step has its own experience reward. The steps are shown in the user interface, inside the Quest Journal. By clicking on a quest on the left side, all the completed steps for this quest are listed on the right side. The amount of experience obtained for a step is not visible in the Journal. While a step might not be required to complete a quest, it can still grant some experience, usually a small amount.

There are 796 quest steps that reward experience.

The amount of experience rewarded for completing a step is determined by:

1. the [level of the area](https://bg3.wiki/wiki/Area_level) that triggers the completion
2. the reward category assigned to the step

There are 11 reward categories, which are not visible anywhere in the user interface. From less to most rewarding:

- CombatCloseBooster (UUID `d28b13b0-e0c0-4b5c-b166-ff17e50322cf`)
- CombatCloseMajor (UUID `fae81b0d-9561-41c4-b71a-883272cfd3da`)
- ProgressBooster (UUID `bbac01c1-eddd-416a-837b-317944d09413`)
- ProgressMajor (UUID `85e62526-1d6d-4efb-8897-c602e530e7bf`)
- CloseBoosterEasy (UUID `ce7f8aea-6f9a-49b8-a3dd-7fb12d2eb745`)
- CombatCloseMain (UUID `7aa9ef5d-b431-4a94-85d9-a68d915d3b64`)
- CloseBoosterHard (UUID `67439439-7cba-4077-81e8-3224086fc6f7`)
- ProgressMain (UUID `0ccb6004-47e8-4356-9299-2f69fdfcb13d`)
- CloseMajor (UUID `436a9e5d-2102-4048-964d-2055a295e73e`)
- BypassedCombatMedium (UUID `86b0c895-49cd-4152-9b1e-dc2acd224025`)
- CloseMain (UUID `572cc0bc-ecf3-4a85-84be-10bdd2d60f3b`)

For example, in the quest [Find the Blood of Lathander](https://bg3.wiki/wiki/Find_the_Blood_of_Lathander) occurring in [Act One](../unsorted/act-one.md), one of the steps is *"We learned that a powerful holy relic, the Blood of Lathander, could be somewhere nearby. We should keep an eye out for it as we explore the monastery."*. Its reward category is "ProgressMajor" and its completion triggers inside the [Rosymorn Monastery](https://bg3.wiki/wiki/Rosymorn_Monastery), which is a level 5 area. So completing this step grants 30 experience.

Some steps reward experience but do not appear in the Quest Journal. They are internally distinguishable for having an objective prefixed by `HIDDEN_`, a description equals to `%%% EMPTY` and their reward category is one of the "Booster" ones. For example, there is a hidden step in the Classroom of the [Crèche Y'llek](https://bg3.wiki/wiki/Cr%C3%A8che_Y'llek). If the party saves [Varrl](https://bg3.wiki/wiki/Varrl) either by talking down the teacher or healing them after the non-lethal injury, they will complete the step and the Quest Journal will not mention it. Its reward category is "CloseBoosterEasy" and its completion triggers in a level 5 area, so completing this hidden step rewards 35 experience.

Some steps also override the level of the area which triggers the completion (internally referenced as "LevelOverride"). For example, in the last objective of the quest [Discover the Artefact's Secrets](https://bg3.wiki/wiki/Discover_the_Artefact's_Secrets), there are three mutually exclusive steps. Two of them override the area level, which is 5, to 6. Their reward category is "CloseMajor" and the override changes the reward from 120 to 145 experience. There are 21 steps in total in the game that override their area level: 4 steps that override it to level 2 and 17 steps that override it to level 6.

There is actually a 12th reward category, "RecruitCompanion", which is rewarded for recruiting the following companions: [Shadowheart](https://bg3.wiki/wiki/Shadowheart), [Astarion](../creatures/astarion.md), [Gale](https://bg3.wiki/wiki/Gale), [Wyll](https://bg3.wiki/wiki/Wyll) and [Karlach](../creatures/karlach.md). Each recruitment rewards 30 xp. However, recruiting [Lae'zel](https://bg3.wiki/wiki/Lae'zel) and non [origin](../character-creation/origins.md) companions does not reward any experience.

There are also 2,731 quest steps without any reward category. They effectively grant 0 experience on completion.

The experience granted by each level and each reward category is described in the following table:

| Area level [7] | Combat<br>Close<br>Booster | Combat<br>Close<br>Major | Progress<br>Booster | Progress<br>Major | Close<br>Booster<br>Easy | Combat<br>Close<br>Main | Close<br>Booster<br>Hard | Progress<br>Main | Close<br>Major | Bypassed<br>Combat<br>Medium | Close<br>Main |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 5 | 5 | 5 | 5 | 15 | 5 | 5 | 20 | 30 | 50 |
| 2 | 5 | 10 | 10 | 10 | 10 | 30 | 15 | 10 | 30 | 50 | 50 |
| 3 | 5 | 10 | 15 | 15 | 15 | 30 | 35 | 30 | 45 | 70 | 75 |
| 4 | 5 | 10 | 20 | 20 | 25 | 30 | 50 | 60 | 60 | 100 | 100 |
| 5 | 10 | 20 | 30 | 30 | 35 | 60 | 80 | 120 | 120 | 200 | 200 |
| 6 | 10 | 25 | 35 | 35 | 40 | 70 | 95 | 145 | 145 | 240 | 240 |
| 7 | 10 | 30 | 45 | 45 | 50 | 80 | 115 | 175 | 175 | 290 | 290 |
| 8 | 10 | 35 | 55 | 55 | 65 | 110 | 145 | 225 | 225 | 360 | 360 |
| 9 | 10 | 40 | 65 | 65 | 90 | 160 | 200 | 320 | 320 | 525 | 525 |
| 10 | 10 | 45 | 75 | 75 | 110 | 200 | 250 | 400 | 400 | 400 | 650 |
| 11 | 10 | 50 | 85 | 85 | 140 | 250 | 320 | 500 | 500 | 500 | 840 |
| 12 | 10 | 60 | 95 | 95 | 175 | 300 | 400 | 640 | 640 | 640 | 1,000 |

The category "CombatCloseMain" is actually never used in the game, and the category "ProgressBooster" is the most used one, it is assigned to 240 quest steps.

The following table shows how many times each reward category is used in the game:

|  | Combat<br>Close<br>Booster | Combat<br>Close<br>Major | Progress<br>Booster | Progress<br>Major | Close<br>Booster<br>Easy | Combat<br>Close<br>Main | Close<br>Booster<br>Hard | Progress<br>Main | Close<br>Major | Bypassed<br>Combat<br>Medium | Close<br>Main |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Quest<br>steps | 2 | 4 | 240 | 121 | 114 | 0 | 64 | 51 | 168 | 9 | 23 |

### Completing Background Goals for Inspiration

Background Goals are completed by making choices which fit the party characters' [backgrounds](https://bg3.wiki/wiki/Background). There are 393 goals in the game, split between 12 backgrounds. Accomplishing background goals also grant [inspirations](inspiration.md).

The amount of experience rewarded for finishing a background goal is determined by:

1. the reward level assigned to the background goal

There is only 1 reward category, which is not visible anywhere in the user interface:

- BackgroundGoal (UUID `90f636c0-2d85-46d8-9760-30b57c664f4b`)

The level is related to the story progression, so goals that trigger later into the game usually have a higher level than goals that trigger at the beginning of the game. The level is not visible anywhere in the user interface For example, the goal "Honing the Darkness" for the background [Acolyte](../backgrounds/acolyte.md) is a level 6 background goal, so it grants 60 experience.

The game briefly opens a window to notify the player when a character completes a background goal. However, as of patch 6, the experience reward announced in the window is sometimes incorrect. The player can consult the Combat Log to see the actual experience reward.

Unlike other sources of experience, only the character who the background goal is for earns the experience (with one exception, see notes below). This means that over time some characters may level up before others. If a levelled-up companion is removed and re-added to the party, they keep the level but lose any excess experience.

The experience granted by each goal level is described in the following table:

| Goal level | Reward |
|---|---|
| 1 | 15 |
| 2 | 20 |
| 3 | 25 |
| 4 | 30 |
| 5 | 50 |
| 6 | 60 |
| 7 | 75 |
| 8 | 95 |
| 9 | 135 |
| 10 | 170 |
| 11 | 220 |
| 12 | 275 |

The level 1 is actually never used in the game, and the level 10 is the most used one, it is assigned to 92 background goals.

The following table shows how many times each level is used in the game:

|  | Level 1 | Level 2 | Level 3 | Level 4 | Level 5 | Level 6 | Level 7 | Level 8 | Level 9 | Level 10 | Level 11 | Level 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Background<br>goals | 0 | 2 | 8 | 1 | 63 | 65 | 40 | 8 | 54 | 92 | 57 | 3 |

## Bugs

- If an enemy was dropped into a chasm by a neutral entity, no experience points will be gained from their death, the same applies if they are crushed by a thrown weapon as the game treats it as if the enemy dies to a fall damage from the weapon itself.

## Notes and references

1. ↑ When recruited into the party, most companions start with the same amount of experience as the player character. However, this is not always the case. [Jaheira](https://bg3.wiki/wiki/Jaheira), for example, joins the party as a level 8 druid, which (while unlikely) may differ from that of the party if they have less experience at that time.
2. ↑ The clothing/armour shown on portraits of the player character and their companions reflects what was worn during their last level-up.
3. ↑ There is a bug which appears during level-up of characters while their inventory window is open. If the player chooses to level-up a character when their inventory window is open, that character's portrait either turns dark or becomes a "web-cam" version. If multiple characters are leveled-up immediately in succession after the first from an open inventory window, *all* of these character portraits are darkened. Conversely, if the player levels up the more than one party member while the first one's inventory window is closed, their portrait(s) remain (or turn back to) normal. Thus, if one wants to avoid this bug, the player character and / or their companions must be leveled-up with their inventory windows closed. This can be done by clicking on the "Level Up" button, just below the character's portrait icon located to the left of the main menu bar, or from the glowing "up arrow" on the upper-left of their portrait on the active party roster. This bug is still present as of the latest [hotfix](https://bg3.wiki/wiki/Patch_notes) issued on 2026-09-29.
4. ↑ If the lead player character is the only member in the active party roster when experience is earned from completing a [background](https://bg3.wiki/wiki/Background) goal, all other companions with lesser xp also realize this gain upon (re)joining the party later on.
5. ↑ If the creature level is lower than the area level, then the game uses the area level instead of the creature level to choose the reward.
6. ↑ 6.0 6.1 [(BG3) Hit MAX LEVEL in Act 2 of Baldur's Gate 3! (Part 2), 50:38](https://www.youtube.com/watch?v=uNrZ1mjBqhU) – Melth
7. ↑ The area level can be overridden; there are 21 steps in the game that override their area level.
