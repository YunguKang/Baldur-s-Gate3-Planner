---
id: mind-sanctuary-haste
title_en: 'Mind Sanctuary: Haste'
section: conditions
source_url: https://bg3.wiki/wiki/Mind_Sanctuary:_Haste
source_revision: 444017
source_lastmod: '2026-11-28T13:57:15Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Condition pages mentioning honour outside parameter
- Honour mode
- Has status groups
- No tick type
- No stack type
- Has stack priority
- No status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- TAD_MIND_SANCTUARY_HASTE
- HASTE
---

# Mind Sanctuary: Haste

This page is about content exclusive to [Honour mode](https://bg3.wiki/wiki/Honour_mode).

**Mind Sanctuary: Haste**

- Affected entity has a +2 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class), [Advantage](https://bg3.wiki/wiki/Advantage) on [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) increases by 9 m (30 ft),*[See: Bugs]* and it can take one additional [Action](https://bg3.wiki/wiki/Resources#Action) per turn.
- When the condition ends, the creature becomes [Lethargic](https://bg3.wiki/wiki/Lethargic).*[See: Bugs]*
- A Hastened creature can not use [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) with its additional action.

## Technical details

UID

`TAD_MIND_SANCTUARY_HASTE`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_RemoveOnRespec](https://bg3.wiki/wiki/SG_RemoveOnRespec)

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): start of turn

[Stack priority](https://bg3.wiki/wiki/Stack_priority): 15

### Honour mode

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `HASTE`

## Notes

- In honour mode, this is the only form of [Hastened](https://bg3.wiki/wiki/Hastened_(condition)) that is not ended by [Slowed](https://bg3.wiki/wiki/Slowed) or similar conditions, due to having a higher stack priority. This also means receiving this condition ends all variants of Slowed or Hastened (i.e., all conditions with stack ID `HASTE` in honour mode) and may potentially cause an already Hastened creature to become [Lethargic](https://bg3.wiki/wiki/Lethargic).

## Bugs

- This condition is immediately removed from a creature when it spends an action point and is only reapplied on the creature's following turn, effectively causing this condition to only grant the benefit of an additional action point each turn.
- The in-game description says it doubles movement speed, but it actually increases it by 9 m (30 ft).
- The in-game description says that [Lethargic](https://bg3.wiki/wiki/Lethargic) is applied when the condition ends, however this is not the case.

## Sources of Mind Sanctuary: Haste

- [Within the Mind Sanctuary](https://bg3.wiki/wiki/Within_the_Mind_Sanctuary)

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
| Mind Sanctuary: HasteHHonour | • Affected entity has a +2 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class), [Advantage](https://bg3.wiki/wiki/Advantage) on [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) increases by 9 m (30 ft),*[See: Bugs]* and it can take one additional [Action](https://bg3.wiki/wiki/Resources#Action) per turn.<br>• When the condition ends, the creature becomes [Lethargic](https://bg3.wiki/wiki/Lethargic).*[See: Bugs]*<br>• A Hastened creature can not use [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) with its additional action. |
| [Mindbroken](https://bg3.wiki/wiki/Mindbroken)HHonour | • Affected entity is [Slowed](https://bg3.wiki/wiki/Slowed) by the Netherbrain's psyche-shattering might. |
| [Mud-Drenched](https://bg3.wiki/wiki/Mud-Drenched)HHonour | • Thick mud halves your [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed), and reduces your [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) by 2. |
| [Slowed](https://bg3.wiki/wiki/Slowed_(Black_Hole))HHonour | • Affected entity's [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is halved, and its [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) are reduced by 2.<br>• The entity can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction) or make more than 1 attack per turn,*[[See: Bugs](https://bg3.wiki/wiki/Slowed_(Black_Hole)#Bugs)]* and can only take either an [Action](https://bg3.wiki/wiki/Resources#Action) or a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](https://bg3.wiki/wiki/Slowed_(Black_Hole)#Bugs)]* |
| [Slowed](https://bg3.wiki/wiki/Slowed)HHonour | • Affected entity's [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is halved, and its [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) are reduced by 2.<br>• The entity can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction)*[[See Notes](https://bg3.wiki/wiki/Slowed#Notes)]* or make more than 1 attack per turn,*[[See: Bugs](https://bg3.wiki/wiki/Slowed#Bugs)]* and can only take either an [Action](https://bg3.wiki/wiki/Resources#Action) or a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](https://bg3.wiki/wiki/Slowed#Bugs)]* |
| [Sword Spider's Haste](https://bg3.wiki/wiki/Sword_Spider%27s_Haste) | • Affected entity has a +2 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class), [Advantage](https://bg3.wiki/wiki/Advantage) on [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is doubled, and it can take one additional [Action](https://bg3.wiki/wiki/Resources#Action) per turn. |
