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

This page is about content exclusive to [Honour mode](../core-rules/difficulty.md).

**Mind Sanctuary: Haste**

- Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[See: Bugs]* and it can take one additional [Action](../core-rules/resources.md) per turn.
- When the condition ends, the creature becomes [Lethargic](lethargic.md).*[See: Bugs]*
- A Hastened creature can not use [Extra Attack](../features/passive/extra-attack.md) with its additional action.

## Technical details

UID

`TAD_MIND_SANCTUARY_HASTE`

[Status groups](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[Loses duration](../core-rules/conditions.md): start of turn

[Stack priority](../core-rules/conditions.md): 15

### Honour mode

[Stack ID](../core-rules/conditions.md): `HASTE`

## Notes

- In honour mode, this is the only form of [Hastened](hastened-condition.md) that is not ended by [Slowed](slowed.md) or similar conditions, due to having a higher stack priority. This also means receiving this condition ends all variants of Slowed or Hastened (i.e., all conditions with stack ID `HASTE` in honour mode) and may potentially cause an already Hastened creature to become [Lethargic](lethargic.md).

## Bugs

- This condition is immediately removed from a creature when it spends an action point and is only reapplied on the creature's following turn, effectively causing this condition to only grant the benefit of an additional action point each turn.
- The in-game description says it doubles movement speed, but it actually increases it by 9 m (30 ft).
- The in-game description says that [Lethargic](lethargic.md) is applied when the condition ends, however this is not the case.

## Sources of Mind Sanctuary: Haste

- [Within the Mind Sanctuary](within-the-mind-sanctuary.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `HASTE`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Absorbed Essence: Illasera](absorbed-essence-illasera.md) | • [Sarevok](../creatures/sarevok-anchev.md) is permanently [Hastened](hastened-condition.md) and can't be [Paralysed](paralysed.md), [Restrained](restrained.md), or have his movement speed reduced in any way. |
| [Black Hole](black-hole-condition.md) (Honour mode only) | • The black hole pulls nearby creatures and deals 3d10+4 [Force](../core-rules/damage-types/force.md) damage. The nearby area is [Difficult Terrain](difficult-terrain.md) and can [Slow](slowed.md) creatures within it.*[[See: Bugs](black-hole-condition.md)]* |
| [Celestial Haste](celestial-haste-condition.md) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](celestial-haste-condition.md)]* and it can take one additional [Action](../core-rules/resources.md) per turn. |
| [Haste Spores](haste-spores-condition.md) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](haste-spores-condition.md)]* and it can take one additional [Action](../core-rules/resources.md) per turn. |
| [Hastened](hastened-condition.md) | • Creature has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](hastened-condition.md)]* and it can take one additional [Action](../core-rules/resources.md) per turn.<br>• When the condition ends, the creature becomes [Lethargic](lethargic.md). |
| Mind Sanctuary: Haste (Honour mode only) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[See: Bugs]* and it can take one additional [Action](../core-rules/resources.md) per turn.<br>• When the condition ends, the creature becomes [Lethargic](lethargic.md).*[See: Bugs]*<br>• A Hastened creature can not use [Extra Attack](../features/passive/extra-attack.md) with its additional action. |
| [Mindbroken](mindbroken.md) (Honour mode only) | • Affected entity is [Slowed](slowed.md) by the Netherbrain's psyche-shattering might. |
| [Mud-Drenched](mud-drenched.md) (Honour mode only) | • Thick mud halves your [Movement Speed](../core-rules/resources.md), and reduces your [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) by 2. |
| [Slowed](slowed-black-hole.md) (Honour mode only) | • Affected entity's [Movement Speed](../core-rules/resources.md) is halved, and its [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) are reduced by 2.<br>• The entity can't take [Reactions](../core-rules/resources.md) or make more than 1 attack per turn,*[[See: Bugs](slowed-black-hole.md)]* and can only take either an [Action](../core-rules/resources.md) or a [Bonus Action](../core-rules/resources.md).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](slowed-black-hole.md)]* |
| [Slowed](slowed.md) (Honour mode only) | • Affected entity's [Movement Speed](../core-rules/resources.md) is halved, and its [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) are reduced by 2.<br>• The entity can't take [Reactions](../core-rules/resources.md)*[[See Notes](slowed.md)]* or make more than 1 attack per turn,*[[See: Bugs](slowed.md)]* and can only take either an [Action](../core-rules/resources.md) or a [Bonus Action](../core-rules/resources.md).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](slowed.md)]* |
| [Sword Spider's Haste](sword-spiders-haste.md) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) is doubled, and it can take one additional [Action](../core-rules/resources.md) per turn. |
