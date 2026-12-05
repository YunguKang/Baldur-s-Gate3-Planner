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

- Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) is doubled, and it can take one additional [Action](../core-rules/resources.md) per turn.

### Honour mode

- A Hastened creature can not use [Extra Attack](../features/passive/extra-attack.md) with its additional action.
- Applying [Slowed](slowed.md) to a Hastened creature ends this condition, and prevents it from being reapplied as long as the creature is Slowed.*[See Notes]*

## Technical details

UID

`SPIDER_SWORD_HASTE`

[Stack ID](../core-rules/conditions.md): `HASTE`

[Status groups](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Condition](technical/sg-condition.md)

[Loses duration](../core-rules/conditions.md): start of turn

[Stack priority](../core-rules/conditions.md): 10

## Notes

- This condition would have been triggered by the `Act1_CMB_StatusOnInit` script, which is responsible for initializing the raid in [Raid the Emerald Grove](../quests/raid-the-emerald-grove.md), but has been commented out. It would have been applied to two [Sword Spiders](../creatures/sword-spider.md) at the beginning of the battle.
- The in-game description says it doubles movement speed, but it actually increases it by 12 m (40 ft).
- Unlike the regular [Hastened](hastened-condition.md) condition, this condition does not inflict the [Lethargic](lethargic.md) debuff when it ends.
- [Terazul](../items/consumables/terazul.md) grants a similar condition, [The Terazul Jitters](the-terazul-jitters.md), which stacks with this condition.
- In honour mode only, Slowed and similar conditions end Sword Spider's Haste. This is because for honour mode specifically, these conditions are assigned the `HASTE` stack ID and a higher stack priority than Sword Spider's Haste.

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `HASTE`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Absorbed Essence: Illasera](absorbed-essence-illasera.md) | • [Sarevok](../creatures/sarevok-anchev.md) is permanently [Hastened](hastened-condition.md) and can't be [Paralysed](paralysed.md), [Restrained](restrained.md), or have his movement speed reduced in any way. |
| [Black Hole](black-hole-condition.md) (Honour mode only) | • The black hole pulls nearby creatures and deals 3d10+4 [Force](../core-rules/damage-types/force.md) damage. The nearby area is [Difficult Terrain](difficult-terrain.md) and can [Slow](slowed.md) creatures within it.*[[See: Bugs](black-hole-condition.md)]* |
| [Celestial Haste](celestial-haste-condition.md) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](celestial-haste-condition.md)]* and it can take one additional [Action](../core-rules/resources.md) per turn. |
| [Haste Spores](haste-spores-condition.md) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](haste-spores-condition.md)]* and it can take one additional [Action](../core-rules/resources.md) per turn. |
| [Hastened](hastened-condition.md) | • Creature has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](hastened-condition.md)]* and it can take one additional [Action](../core-rules/resources.md) per turn.<br>• When the condition ends, the creature becomes [Lethargic](lethargic.md). |
| [Mind Sanctuary: Haste](mind-sanctuary-haste.md) (Honour mode only) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](mind-sanctuary-haste.md)]* and it can take one additional [Action](../core-rules/resources.md) per turn.<br>• When the condition ends, the creature becomes [Lethargic](lethargic.md).*[[See: Bugs](mind-sanctuary-haste.md)]*<br>• A Hastened creature can not use [Extra Attack](../features/passive/extra-attack.md) with its additional action. |
| [Mindbroken](mindbroken.md) (Honour mode only) | • Affected entity is [Slowed](slowed.md) by the Netherbrain's psyche-shattering might. |
| [Mud-Drenched](mud-drenched.md) (Honour mode only) | • Thick mud halves your [Movement Speed](../core-rules/resources.md), and reduces your [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) by 2. |
| [Slowed](slowed-black-hole.md) (Honour mode only) | • Affected entity's [Movement Speed](../core-rules/resources.md) is halved, and its [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) are reduced by 2.<br>• The entity can't take [Reactions](../core-rules/resources.md) or make more than 1 attack per turn,*[[See: Bugs](slowed-black-hole.md)]* and can only take either an [Action](../core-rules/resources.md) or a [Bonus Action](../core-rules/resources.md).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](slowed-black-hole.md)]* |
| [Slowed](slowed.md) (Honour mode only) | • Affected entity's [Movement Speed](../core-rules/resources.md) is halved, and its [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) are reduced by 2.<br>• The entity can't take [Reactions](../core-rules/resources.md)*[[See Notes](slowed.md)]* or make more than 1 attack per turn,*[[See: Bugs](slowed.md)]* and can only take either an [Action](../core-rules/resources.md) or a [Bonus Action](../core-rules/resources.md).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](slowed.md)]* |
| Sword Spider's Haste | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) is doubled, and it can take one additional [Action](../core-rules/resources.md) per turn. |
