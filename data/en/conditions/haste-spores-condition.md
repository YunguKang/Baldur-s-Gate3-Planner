---
id: haste-spores-condition
title_en: Haste Spores (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Haste_Spores_(condition)
source_revision: 435656
source_lastmod: '2026-11-28T13:55:16Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Condition pages mentioning honour outside parameter
- Condition pages with honour properties
- Has status groups
- No tick type
- No stack type
- Has stack priority
- No status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- HASTE_SURFACE
- HASTE
---

# Haste Spores (condition)

**Haste Spores**

- Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[See: Bugs]* and it can take one additional [Action](../core-rules/resources.md) per turn.

### Honour mode

- A Hastened creature can not use [Extra Attack](../features/passive/extra-attack.md) with its additional action.
- Applying [Slowed](slowed.md) to a Hastened creature ends this condition, and prevents it from being reapplied as long as the creature is Slowed.*[See Notes]*

## Technical details

UID

`HASTE_SURFACE`

[Stack ID](../core-rules/conditions.md): `HASTE`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Surface](https://bg3.wiki/wiki/SG_Surface), [SG_Condition](https://bg3.wiki/wiki/SG_Condition)

[Loses duration](../core-rules/conditions.md): start of turn

[Stack priority](../core-rules/conditions.md): 10

## Notes

- Unlike the regular [Hastened](hastened-condition.md) condition, this condition does not inflict the [Lethargic](lethargic.md) debuff when it ends.
- [Terazul](https://bg3.wiki/wiki/Terazul) grants a similar condition, [The Terazul Jitters](https://bg3.wiki/wiki/The_Terazul_Jitters), which stacks with this condition.
- In honour mode only, Slowed and similar conditions end Haste Spores. This is because for honour mode specifically, these conditions are assigned the `HASTE` stack ID and a higher stack priority than Haste Spores.

## Bugs

- The in-game description says it doubles movement speed, but it actually increases it by 9 m (30 ft).

## Sources of Haste Spores

- [Haste Spores](https://bg3.wiki/wiki/Haste_Spores_(cloud))
- [Haste Spores](../features/actions/haste-spores.md)

## Conditions with the same stack ID

Conditions with the

stack ID

HASTE

, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Absorbed Essence: Illasera](https://bg3.wiki/wiki/Absorbed_Essence:_Illasera) | • [Sarevok](../creatures/sarevok-anchev.md) is permanently [Hastened](hastened-condition.md) and can't be [Paralysed](paralysed.md), [Restrained](restrained.md), or have his movement speed reduced in any way. |
| [Black Hole](https://bg3.wiki/wiki/Black_Hole_(condition))HHonour | • The black hole pulls nearby creatures and deals 3d10+4 [Force](../core-rules/damage-types/force.md) damage. The nearby area is [Difficult Terrain](difficult-terrain.md) and can [Slow](slowed.md) creatures within it.*[[See: Bugs](https://bg3.wiki/wiki/Black_Hole_(condition)#Bugs)]* |
| [Celestial Haste](celestial-haste-condition.md) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](celestial-haste-condition.md)]* and it can take one additional [Action](../core-rules/resources.md) per turn. |
| Haste Spores | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[See: Bugs]* and it can take one additional [Action](../core-rules/resources.md) per turn. |
| [Hastened](hastened-condition.md) | • Creature has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](hastened-condition.md)]* and it can take one additional [Action](../core-rules/resources.md) per turn.<br>• When the condition ends, the creature becomes [Lethargic](lethargic.md). |
| [Mind Sanctuary: Haste](https://bg3.wiki/wiki/Mind_Sanctuary:_Haste)HHonour | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](https://bg3.wiki/wiki/Mind_Sanctuary:_Haste#Bugs)]* and it can take one additional [Action](../core-rules/resources.md) per turn.<br>• When the condition ends, the creature becomes [Lethargic](lethargic.md).*[[See: Bugs](https://bg3.wiki/wiki/Mind_Sanctuary:_Haste#Bugs)]*<br>• A Hastened creature can not use [Extra Attack](../features/passive/extra-attack.md) with its additional action. |
| [Mindbroken](https://bg3.wiki/wiki/Mindbroken)HHonour | • Affected entity is [Slowed](slowed.md) by the Netherbrain's psyche-shattering might. |
| [Mud-Drenched](https://bg3.wiki/wiki/Mud-Drenched)HHonour | • Thick mud halves your [Movement Speed](../core-rules/resources.md), and reduces your [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) by 2. |
| [Slowed](https://bg3.wiki/wiki/Slowed_(Black_Hole))HHonour | • Affected entity's [Movement Speed](../core-rules/resources.md) is halved, and its [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) are reduced by 2.<br>• The entity can't take [Reactions](../core-rules/resources.md) or make more than 1 attack per turn,*[[See: Bugs](https://bg3.wiki/wiki/Slowed_(Black_Hole)#Bugs)]* and can only take either an [Action](../core-rules/resources.md) or a [Bonus Action](../core-rules/resources.md).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](https://bg3.wiki/wiki/Slowed_(Black_Hole)#Bugs)]* |
| [Slowed](slowed.md)HHonour | • Affected entity's [Movement Speed](../core-rules/resources.md) is halved, and its [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) are reduced by 2.<br>• The entity can't take [Reactions](../core-rules/resources.md)*[[See Notes](slowed.md)]* or make more than 1 attack per turn,*[[See: Bugs](slowed.md)]* and can only take either an [Action](../core-rules/resources.md) or a [Bonus Action](../core-rules/resources.md).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](slowed.md)]* |
| [Sword Spider's Haste](https://bg3.wiki/wiki/Sword_Spider's_Haste) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) is doubled, and it can take one additional [Action](../core-rules/resources.md) per turn. |
