---
id: slowed
title_en: Slowed
section: conditions
source_url: https://bg3.wiki/wiki/Slowed
source_revision: 445373
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Condition pages with honour properties
- Conditions with shared stack IDs
- No status groups
- Has tick type
- No stack type
- Has stack priority
- No status properties
- Bugs
- Conditions
uids:
- SLOW
- SLOW
- HASTE
---

# Slowed

**Slowed**

- Affected entity's [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is halved, and its [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) are reduced by 2.
- The entity can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction)*[See Notes]* or make more than 1 attack per turn,*[See: Bugs]* and can only take either an [Action](https://bg3.wiki/wiki/Resources#Action) or a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).
- Spells cast might be delayed for 1 turn.*[See: Bugs]*

### Honour mode

- Slowed creatures cannot be [Hastened](https://bg3.wiki/wiki/Hastened_(condition)), and Slowing a creature will end Haste.

## Technical details

UID

`SLOW`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `SLOW`

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): end of turn

### Honour mode

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `HASTE`

[Stack priority](https://bg3.wiki/wiki/Stack_priority): 12

## Passive: Slow: Actions

[Slow: Actions](https://bg3.wiki/wiki/Slow:_Actions)

You can't take both an action and a bonus action. If you take an action, you lose a bonus action, and vice versa.

You also can't make more than 1 attack per turn.

## Passive: Slow: Casting

[Slow: Casting](https://bg3.wiki/wiki/Slow:_Casting)

If you cast a spell that costs 1 [Action](https://bg3.wiki/wiki/Resources#Action), roll a d20. On 11 or higher, you hang in prepare phase and skip turn. On your next turn you must spend an action point and finish casting. If you don't have an action point, the spell is cancelled.

## Notes

- Blocks the [Reaction](https://bg3.wiki/wiki/Resources#Reaction) resource only. Does not prevent other [Reactions](https://bg3.wiki/wiki/Reactions) from being used.

## Bugs

- [Slow: Casting](https://bg3.wiki/wiki/Slow:_Casting) is non-functional and spells cast by slowed creatures will never be delayed.
- [Slow: Actions](https://bg3.wiki/wiki/Slow:_Actions) does not prevent a creature from making multiple attacks unless they somehow become Slowed between attacks on their own turn.

## Sources of Slowed

- [Scroll of Slow](https://bg3.wiki/wiki/Scroll_of_Slow)
- [Prey Decelerator](https://bg3.wiki/wiki/Prey_Decelerator)
- [Bloody Bonesaw](https://bg3.wiki/wiki/Bloody_Bonesaw)
- [Brutal Servitude](https://bg3.wiki/wiki/Brutal_Servitude)
- [Chilling Overflow](https://bg3.wiki/wiki/Chilling_Overflow)
- [Flurry of Moths: Mighty Blinding Swarm](https://bg3.wiki/wiki/Flurry_of_Moths:_Mighty_Blinding_Swarm)
- [Slow](https://bg3.wiki/wiki/Slow)
- [Wild Magic: Slow](https://bg3.wiki/wiki/Wild_Magic:_Slow)
- [Incise Ligaments](https://bg3.wiki/wiki/Incise_Ligaments)

## Conditions with the same stack ID

Explorer/Balanced/TacticianHonour

Conditions with the [stack ID](https://bg3.wiki/wiki/Stack_ID) `SLOW`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Black Hole](https://bg3.wiki/wiki/Black_Hole_(condition)) | • The black hole pulls nearby creatures and deals 3d10+4 [Force](https://bg3.wiki/wiki/Force) damage. The nearby area is [Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain) and can Slow creatures within it.*[[See: Bugs](https://bg3.wiki/wiki/Black_Hole_(condition)#Bugs)]* |
| [Mindbroken](https://bg3.wiki/wiki/Mindbroken) | • Affected entity is Slowed by the Netherbrain's psyche-shattering might. |
| [Mud-Drenched](https://bg3.wiki/wiki/Mud-Drenched) | • Thick mud halves your [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed), and reduces your [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) by 2. |
| [Slowed](https://bg3.wiki/wiki/Slowed_(Black_Hole)) | • Affected entity's [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is halved, and its [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) are reduced by 2.<br>• The entity can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction) or make more than 1 attack per turn,*[[See: Bugs](https://bg3.wiki/wiki/Slowed_(Black_Hole)#Bugs)]* and can only take either an [Action](https://bg3.wiki/wiki/Resources#Action) or a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](https://bg3.wiki/wiki/Slowed_(Black_Hole)#Bugs)]* |
| Slowed | • Affected entity's [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is halved, and its [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) are reduced by 2.<br>• The entity can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction)*[See Notes]* or make more than 1 attack per turn,*[See: Bugs]* and can only take either an [Action](https://bg3.wiki/wiki/Resources#Action) or a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).<br>• Spells cast might be delayed for 1 turn.*[See: Bugs]* |

Conditions with the [stack ID](https://bg3.wiki/wiki/Stack_ID) `HASTE`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Absorbed Essence: Illasera](https://bg3.wiki/wiki/Absorbed_Essence:_Illasera) | • [Sarevok](https://bg3.wiki/wiki/Sarevok_Anchev) is permanently [Hastened](https://bg3.wiki/wiki/Hastened_(condition)) and can't be [Paralysed](https://bg3.wiki/wiki/Paralysed), [Restrained](https://bg3.wiki/wiki/Restrained_(condition)), or have his movement speed reduced in any way. |
| [Black Hole](https://bg3.wiki/wiki/Black_Hole_(condition))HHonour | • The black hole pulls nearby creatures and deals 3d10+4 [Force](https://bg3.wiki/wiki/Force) damage. The nearby area is [Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain) and can Slow creatures within it.*[[See: Bugs](https://bg3.wiki/wiki/Black_Hole_(condition)#Bugs)]* |
| [Celestial Haste](https://bg3.wiki/wiki/Celestial_Haste_(condition)) | • Affected entity has a +2 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class), [Advantage](https://bg3.wiki/wiki/Advantage) on [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) increases by 9 m (30 ft),*[[See: Bugs](https://bg3.wiki/wiki/Celestial_Haste_(condition)#Bugs)]* and it can take one additional [Action](https://bg3.wiki/wiki/Resources#Action) per turn. |
| [Haste Spores](https://bg3.wiki/wiki/Haste_Spores_(condition)) | • Affected entity has a +2 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class), [Advantage](https://bg3.wiki/wiki/Advantage) on [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) increases by 9 m (30 ft),*[[See: Bugs](https://bg3.wiki/wiki/Haste_Spores_(condition)#Bugs)]* and it can take one additional [Action](https://bg3.wiki/wiki/Resources#Action) per turn. |
| [Hastened](https://bg3.wiki/wiki/Hastened_(condition)) | • Creature has a +2 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class), [Advantage](https://bg3.wiki/wiki/Advantage) on [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) increases by 9 m (30 ft),*[[See: Bugs](https://bg3.wiki/wiki/Hastened_(condition)#Bugs)]* and it can take one additional [Action](https://bg3.wiki/wiki/Resources#Action) per turn.<br>• When the condition ends, the creature becomes [Lethargic](https://bg3.wiki/wiki/Lethargic). |
| [Mind Sanctuary: Haste](https://bg3.wiki/wiki/Mind_Sanctuary:_Haste)HHonour | • Affected entity has a +2 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class), [Advantage](https://bg3.wiki/wiki/Advantage) on [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) increases by 9 m (30 ft),*[[See: Bugs](https://bg3.wiki/wiki/Mind_Sanctuary:_Haste#Bugs)]* and it can take one additional [Action](https://bg3.wiki/wiki/Resources#Action) per turn.<br>• When the condition ends, the creature becomes [Lethargic](https://bg3.wiki/wiki/Lethargic).*[[See: Bugs](https://bg3.wiki/wiki/Mind_Sanctuary:_Haste#Bugs)]*<br>• A Hastened creature can not use [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) with its additional action. |
| [Mindbroken](https://bg3.wiki/wiki/Mindbroken)HHonour | • Affected entity is Slowed by the Netherbrain's psyche-shattering might. |
| [Mud-Drenched](https://bg3.wiki/wiki/Mud-Drenched)HHonour | • Thick mud halves your [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed), and reduces your [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) by 2. |
| [Slowed](https://bg3.wiki/wiki/Slowed_(Black_Hole))HHonour | • Affected entity's [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is halved, and its [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) are reduced by 2.<br>• The entity can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction) or make more than 1 attack per turn,*[[See: Bugs](https://bg3.wiki/wiki/Slowed_(Black_Hole)#Bugs)]* and can only take either an [Action](https://bg3.wiki/wiki/Resources#Action) or a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](https://bg3.wiki/wiki/Slowed_(Black_Hole)#Bugs)]* |
| SlowedHHonour | • Affected entity's [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is halved, and its [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) are reduced by 2.<br>• The entity can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction)*[See Notes]* or make more than 1 attack per turn,*[See: Bugs]* and can only take either an [Action](https://bg3.wiki/wiki/Resources#Action) or a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).<br>• Spells cast might be delayed for 1 turn.*[See: Bugs]* |
| [Sword Spider's Haste](https://bg3.wiki/wiki/Sword_Spider%27s_Haste) | • Affected entity has a +2 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class), [Advantage](https://bg3.wiki/wiki/Advantage) on [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is doubled, and it can take one additional [Action](https://bg3.wiki/wiki/Resources#Action) per turn. |
