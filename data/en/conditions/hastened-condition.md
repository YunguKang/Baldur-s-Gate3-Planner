---
id: hastened-condition
title_en: Hastened (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Hastened_(condition)
source_revision: 435658
source_lastmod: '2026-11-28T13:54:19Z'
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
- HASTE
- HASTE
---

# Hastened (condition)

**Hastened**

- Creature has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[See: Bugs]* and it can take one additional [Action](../core-rules/resources.md) per turn.
- When the condition ends, the creature becomes [Lethargic](lethargic.md).

### Honour mode

- A Hastened creature can not use [Extra Attack](../features/passive/extra-attack.md) with its additional action.
- Applying [Slowed](slowed.md) to a Hastened creature ends this condition, and prevents it from being reapplied as long as the creature is Slowed.*[See Notes]*

## Technical details

UID

`HASTE`

[Stack ID](../core-rules/conditions.md): `HASTE`

[Status groups](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[Loses duration](../core-rules/conditions.md): start of turn

[Stack priority](../core-rules/conditions.md): 10

## Condition: Lethargic

**[Lethargic](lethargic.md)**

Duration: 1 turn

- Consumed by exhaustion in the aftermath of [Haste](../spells/level-3/haste.md).
- Can't [move](../core-rules/resources.md) or take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md).

## Notes

- [Terazul](../items/consumables/terazul.md) grants a similar condition, [The Terazul Jitters](the-terazul-jitters.md), which stacks with this condition.
- In honour mode only, [Slowed](slowed.md) and similar conditions end Hastened. This is because for honour mode specifically, these conditions are assigned the `HASTE` stack ID and a higher stack priority than Hastened.
  - [Mind Sanctuary: Haste](mind-sanctuary-haste.md) also ends Hastened in honour mode, potentially causing creatures to accidentally become [Lethargic](lethargic.md).

## Bugs

- The in-game description says it doubles movement speed, but it actually increases it by 9 m (30 ft).

## Sources of Hastened

- [Potion of Speed](../items/consumables/potion-of-speed.md)
- [Scroll of Haste](../items/consumables/scroll-of-haste.md)
- [Haste](../spells/level-3/haste.md)
- [Magic Allergy: Chaotic Offence](../features/actions/magic-allergy-chaotic-offence.md)
- [Myrmidon's Immolation](../features/actions/myrmidons-immolation.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `HASTE`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Absorbed Essence: Illasera](absorbed-essence-illasera.md) | • [Sarevok](../creatures/sarevok-anchev.md) is permanently Hastened and can't be [Paralysed](paralysed.md), [Restrained](restrained.md), or have his movement speed reduced in any way. |
| [Black Hole](black-hole-condition.md) (Honour mode only) | • The black hole pulls nearby creatures and deals 3d10+4 [Force](../core-rules/damage-types/force.md) damage. The nearby area is [Difficult Terrain](difficult-terrain.md) and can [Slow](slowed.md) creatures within it.*[[See: Bugs](black-hole-condition.md)]* |
| [Celestial Haste](celestial-haste-condition.md) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](celestial-haste-condition.md)]* and it can take one additional [Action](../core-rules/resources.md) per turn. |
| [Haste Spores](haste-spores-condition.md) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](haste-spores-condition.md)]* and it can take one additional [Action](../core-rules/resources.md) per turn. |
| Hastened | • Creature has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[See: Bugs]* and it can take one additional [Action](../core-rules/resources.md) per turn.<br>• When the condition ends, the creature becomes [Lethargic](lethargic.md). |
| [Mind Sanctuary: Haste](mind-sanctuary-haste.md) (Honour mode only) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](mind-sanctuary-haste.md)]* and it can take one additional [Action](../core-rules/resources.md) per turn.<br>• When the condition ends, the creature becomes [Lethargic](lethargic.md).*[[See: Bugs](mind-sanctuary-haste.md)]*<br>• A Hastened creature can not use [Extra Attack](../features/passive/extra-attack.md) with its additional action. |
| [Mindbroken](mindbroken.md) (Honour mode only) | • Affected entity is [Slowed](slowed.md) by the Netherbrain's psyche-shattering might. |
| [Mud-Drenched](mud-drenched.md) (Honour mode only) | • Thick mud halves your [Movement Speed](../core-rules/resources.md), and reduces your [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) by 2. |
| [Slowed](slowed-black-hole.md) (Honour mode only) | • Affected entity's [Movement Speed](../core-rules/resources.md) is halved, and its [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) are reduced by 2.<br>• The entity can't take [Reactions](../core-rules/resources.md) or make more than 1 attack per turn,*[[See: Bugs](slowed-black-hole.md)]* and can only take either an [Action](../core-rules/resources.md) or a [Bonus Action](../core-rules/resources.md).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](slowed-black-hole.md)]* |
| [Slowed](slowed.md) (Honour mode only) | • Affected entity's [Movement Speed](../core-rules/resources.md) is halved, and its [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) are reduced by 2.<br>• The entity can't take [Reactions](../core-rules/resources.md)*[[See Notes](slowed.md)]* or make more than 1 attack per turn,*[[See: Bugs](slowed.md)]* and can only take either an [Action](../core-rules/resources.md) or a [Bonus Action](../core-rules/resources.md).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](slowed.md)]* |
| [Sword Spider's Haste](sword-spiders-haste.md) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) is doubled, and it can take one additional [Action](../core-rules/resources.md) per turn. |
