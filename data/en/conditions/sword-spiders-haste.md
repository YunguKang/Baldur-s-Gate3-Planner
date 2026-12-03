---
id: sword-spiders-haste
title_en: Sword Spider's Haste
section: conditions
source_url: https://bg3.wiki/wiki/Sword_Spider's_Haste
source_revision: 445492
source_lastmod: '2026-11-28T13:56:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Condition pages mentioning honour outside parameter
- Conditions without sources
- Condition pages with honour properties
- Unobtainable
- Has status groups
- No tick type
- No stack type
- Has stack priority
- No status properties
- Conditions with shared stack IDs
- Conditions
uids:
- SPIDER_SWORD_HASTE
- HASTE
---

# Sword Spider's Haste

|  | This article is about content – such as characters, quests, items, or mechanics – that **does not appear in normal gameplay** as of Patch 8, but can still be accessed through third party tools. |
|---|---|

**Sword Spider's Haste**

- Affected entity has a +2 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class), [Advantage](https://bg3.wiki/wiki/Advantage) on [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is doubled, and it can take one additional [Action](https://bg3.wiki/wiki/Resources#Action) per turn.

### Honour mode

- A Hastened creature can not use [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) with its additional action.
- Applying [Slowed](https://bg3.wiki/wiki/Slowed) to a Hastened creature ends this condition, and prevents it from being reapplied as long as the creature is Slowed.*[See Notes]*

## Technical details

UID

`SPIDER_SWORD_HASTE`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `HASTE`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Surface](https://bg3.wiki/wiki/SG_Surface), [SG_Condition](https://bg3.wiki/wiki/SG_Condition)

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): start of turn

[Stack priority](https://bg3.wiki/wiki/Stack_priority): 10

## Notes

- This condition would have been triggered by the `Act1_CMB_StatusOnInit` script, which is responsible for initializing the raid in [Raid the Emerald Grove](https://bg3.wiki/wiki/Raid_the_Emerald_Grove), but has been commented out. It would have been applied to two [Sword Spiders](https://bg3.wiki/wiki/Sword_Spider) at the beginning of the battle.
- The in-game description says it doubles movement speed, but it actually increases it by 12 m (40 ft).
- Unlike the regular [Hastened](https://bg3.wiki/wiki/Hastened_(condition)) condition, this condition does not inflict the [Lethargic](https://bg3.wiki/wiki/Lethargic) debuff when it ends.
- [Terazul](https://bg3.wiki/wiki/Terazul) grants a similar condition, [The Terazul Jitters](https://bg3.wiki/wiki/The_Terazul_Jitters), which stacks with this condition.
- In honour mode only, Slowed and similar conditions end Sword Spider's Haste. This is because for honour mode specifically, these conditions are assigned the `HASTE` stack ID and a higher stack priority than Sword Spider's Haste.

## Conditions with the same stack ID

Conditions with the

stack ID

HASTE

, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Absorbed Essence: Illasera](https://bg3.wiki/wiki/Absorbed_Essence:_Illasera) | • [Sarevok](https://bg3.wiki/wiki/Sarevok_Anchev) is permanently [Hastened](https://bg3.wiki/wiki/Hastened_(condition)) and can't be [Paralysed](https://bg3.wiki/wiki/Paralysed), [Restrained](https://bg3.wiki/wiki/Restrained_(condition)), or have his movement speed reduced in any way. |
| [Black Hole](https://bg3.wiki/wiki/Black_Hole_(condition))HHonour | • The black hole pulls nearby creatures and deals 3d10+4 [Force](https://bg3.wiki/wiki/Force) damage. The nearby area is [Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain) and can [Slow](https://bg3.wiki/wiki/Slowed) creatures within it.*[[See: Bugs](https://bg3.wiki/wiki/Black_Hole_(condition)#Bugs)]* |
| [Celestial Haste](https://bg3.wiki/wiki/Celestial_Haste_(condition)) | • Affected entity has a +2 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class), [Advantage](https://bg3.wiki/wiki/Advantage) on [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) increases by 9 m (30 ft),*[[See: Bugs](https://bg3.wiki/wiki/Celestial_Haste_(condition)#Bugs)]* and it can take one additional [Action](https://bg3.wiki/wiki/Resources#Action) per turn. |
| [Haste Spores](https://bg3.wiki/wiki/Haste_Spores_(condition)) | • Affected entity has a +2 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class), [Advantage](https://bg3.wiki/wiki/Advantage) on [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) increases by 9 m (30 ft),*[[See: Bugs](https://bg3.wiki/wiki/Haste_Spores_(condition)#Bugs)]* and it can take one additional [Action](https://bg3.wiki/wiki/Resources#Action) per turn. |
| [Hastened](https://bg3.wiki/wiki/Hastened_(condition)) | • Creature has a +2 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class), [Advantage](https://bg3.wiki/wiki/Advantage) on [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) increases by 9 m (30 ft),*[[See: Bugs](https://bg3.wiki/wiki/Hastened_(condition)#Bugs)]* and it can take one additional [Action](https://bg3.wiki/wiki/Resources#Action) per turn.<br>• When the condition ends, the creature becomes [Lethargic](https://bg3.wiki/wiki/Lethargic). |
| [Mind Sanctuary: Haste](https://bg3.wiki/wiki/Mind_Sanctuary:_Haste)HHonour | • Affected entity has a +2 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class), [Advantage](https://bg3.wiki/wiki/Advantage) on [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) increases by 9 m (30 ft),*[[See: Bugs](https://bg3.wiki/wiki/Mind_Sanctuary:_Haste#Bugs)]* and it can take one additional [Action](https://bg3.wiki/wiki/Resources#Action) per turn.<br>• When the condition ends, the creature becomes [Lethargic](https://bg3.wiki/wiki/Lethargic).*[[See: Bugs](https://bg3.wiki/wiki/Mind_Sanctuary:_Haste#Bugs)]*<br>• A Hastened creature can not use [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) with its additional action. |
| [Mindbroken](https://bg3.wiki/wiki/Mindbroken)HHonour | • Affected entity is [Slowed](https://bg3.wiki/wiki/Slowed) by the Netherbrain's psyche-shattering might. |
| [Mud-Drenched](https://bg3.wiki/wiki/Mud-Drenched)HHonour | • Thick mud halves your [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed), and reduces your [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) by 2. |
| [Slowed](https://bg3.wiki/wiki/Slowed_(Black_Hole))HHonour | • Affected entity's [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is halved, and its [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) are reduced by 2.<br>• The entity can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction) or make more than 1 attack per turn,*[[See: Bugs](https://bg3.wiki/wiki/Slowed_(Black_Hole)#Bugs)]* and can only take either an [Action](https://bg3.wiki/wiki/Resources#Action) or a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](https://bg3.wiki/wiki/Slowed_(Black_Hole)#Bugs)]* |
| [Slowed](https://bg3.wiki/wiki/Slowed)HHonour | • Affected entity's [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is halved, and its [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) are reduced by 2.<br>• The entity can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction)*[[See Notes](https://bg3.wiki/wiki/Slowed#Notes)]* or make more than 1 attack per turn,*[[See: Bugs](https://bg3.wiki/wiki/Slowed#Bugs)]* and can only take either an [Action](https://bg3.wiki/wiki/Resources#Action) or a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](https://bg3.wiki/wiki/Slowed#Bugs)]* |
| Sword Spider's Haste | • Affected entity has a +2 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class), [Advantage](https://bg3.wiki/wiki/Advantage) on [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is doubled, and it can take one additional [Action](https://bg3.wiki/wiki/Resources#Action) per turn. |
