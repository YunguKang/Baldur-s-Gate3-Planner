---
id: celestial-haste-condition
title_en: Celestial Haste (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Celestial_Haste_(condition)
source_revision: 434787
source_lastmod: '2026-11-28T13:54:54Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Condition pages mentioning honour outside parameter
- Condition pages with honour properties
- No status groups
- No tick type
- No stack type
- Has stack priority
- No status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- MAG_CELESTIAL_HASTE
- HASTE
---

# Celestial Haste (condition)

**Celestial Haste**

- Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[See: Bugs]* and it can take one additional [Action](../core-rules/resources.md) per turn.

### Honour mode

- A Hastened creature can not use [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) with its additional action.
- Applying [Slowed](https://bg3.wiki/wiki/Slowed) to a Hastened creature ends this condition, and prevents it from being reapplied as long as the creature is Slowed.*[See Notes]*

## Technical details

UID

`MAG_CELESTIAL_HASTE`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `HASTE`

[Loses duration](../core-rules/conditions.md): start of turn

[Stack priority](https://bg3.wiki/wiki/Stack_priority): 10

## Notes

- Unlike the regular [Hastened](https://bg3.wiki/wiki/Hastened_(condition)) condition, this condition does not inflict the [Lethargic](https://bg3.wiki/wiki/Lethargic) debuff when it ends.
- [Terazul](https://bg3.wiki/wiki/Terazul) grants a similar condition, [The Terazul Jitters](https://bg3.wiki/wiki/The_Terazul_Jitters), which stacks with this condition.
- In honour mode only, Slowed and similar conditions end Celestial Haste. This is because for honour mode specifically, these conditions are assigned the `HASTE` stack ID and a higher stack priority than Celestial Haste.

## Bugs

- The in-game description says it doubles the movement speed, but it actually increases it by 9 m (30 ft).

## Sources of Celestial Haste

- [Celestial Haste](https://bg3.wiki/wiki/Celestial_Haste)

## Conditions with the same stack ID

Conditions with the

stack ID

HASTE

, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Absorbed Essence: Illasera](https://bg3.wiki/wiki/Absorbed_Essence:_Illasera) | • [Sarevok](https://bg3.wiki/wiki/Sarevok_Anchev) is permanently [Hastened](https://bg3.wiki/wiki/Hastened_(condition)) and can't be [Paralysed](paralysed.md), [Restrained](https://bg3.wiki/wiki/Restrained_(condition)), or have his movement speed reduced in any way. |
| [Black Hole](https://bg3.wiki/wiki/Black_Hole_(condition))HHonour | • The black hole pulls nearby creatures and deals 3d10+4 [Force](https://bg3.wiki/wiki/Force) damage. The nearby area is [Difficult Terrain](difficult-terrain.md) and can [Slow](https://bg3.wiki/wiki/Slowed) creatures within it.*[[See: Bugs](https://bg3.wiki/wiki/Black_Hole_(condition)#Bugs)]* |
| Celestial Haste | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[See: Bugs]* and it can take one additional [Action](../core-rules/resources.md) per turn. |
| [Haste Spores](https://bg3.wiki/wiki/Haste_Spores_(condition)) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](https://bg3.wiki/wiki/Haste_Spores_(condition)#Bugs)]* and it can take one additional [Action](../core-rules/resources.md) per turn. |
| [Hastened](https://bg3.wiki/wiki/Hastened_(condition)) | • Creature has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](https://bg3.wiki/wiki/Hastened_(condition)#Bugs)]* and it can take one additional [Action](../core-rules/resources.md) per turn.<br>• When the condition ends, the creature becomes [Lethargic](https://bg3.wiki/wiki/Lethargic). |
| [Mind Sanctuary: Haste](https://bg3.wiki/wiki/Mind_Sanctuary:_Haste)HHonour | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](https://bg3.wiki/wiki/Mind_Sanctuary:_Haste#Bugs)]* and it can take one additional [Action](../core-rules/resources.md) per turn.<br>• When the condition ends, the creature becomes [Lethargic](https://bg3.wiki/wiki/Lethargic).*[[See: Bugs](https://bg3.wiki/wiki/Mind_Sanctuary:_Haste#Bugs)]*<br>• A Hastened creature can not use [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) with its additional action. |
| [Mindbroken](https://bg3.wiki/wiki/Mindbroken)HHonour | • Affected entity is [Slowed](https://bg3.wiki/wiki/Slowed) by the Netherbrain's psyche-shattering might. |
| [Mud-Drenched](https://bg3.wiki/wiki/Mud-Drenched)HHonour | • Thick mud halves your [Movement Speed](../core-rules/resources.md), and reduces your [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) by 2. |
| [Slowed](https://bg3.wiki/wiki/Slowed_(Black_Hole))HHonour | • Affected entity's [Movement Speed](../core-rules/resources.md) is halved, and its [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) are reduced by 2.<br>• The entity can't take [Reactions](../core-rules/resources.md) or make more than 1 attack per turn,*[[See: Bugs](https://bg3.wiki/wiki/Slowed_(Black_Hole)#Bugs)]* and can only take either an [Action](../core-rules/resources.md) or a [Bonus Action](../core-rules/resources.md).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](https://bg3.wiki/wiki/Slowed_(Black_Hole)#Bugs)]* |
| [Slowed](https://bg3.wiki/wiki/Slowed)HHonour | • Affected entity's [Movement Speed](../core-rules/resources.md) is halved, and its [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) are reduced by 2.<br>• The entity can't take [Reactions](../core-rules/resources.md)*[[See Notes](https://bg3.wiki/wiki/Slowed#Notes)]* or make more than 1 attack per turn,*[[See: Bugs](https://bg3.wiki/wiki/Slowed#Bugs)]* and can only take either an [Action](../core-rules/resources.md) or a [Bonus Action](../core-rules/resources.md).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](https://bg3.wiki/wiki/Slowed#Bugs)]* |
| [Sword Spider's Haste](https://bg3.wiki/wiki/Sword_Spider's_Haste) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), its [Movement Speed](../core-rules/resources.md) is doubled, and it can take one additional [Action](../core-rules/resources.md) per turn. |
