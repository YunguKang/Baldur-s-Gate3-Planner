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

- Affected entity's [Movement Speed](../core-rules/resources.md) is halved, and its [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) are reduced by 2.
- The entity can't take [Reactions](../core-rules/resources.md)*[See Notes]* or make more than 1 attack per turn,*[See: Bugs]* and can only take either an [Action](../core-rules/resources.md) or a [Bonus Action](../core-rules/resources.md).
- Spells cast might be delayed for 1 turn.*[See: Bugs]*

### Honour mode

- Slowed creatures cannot be [Hastened](hastened-condition.md), and Slowing a creature will end Haste.

## Technical details

UID

`SLOW`

[Stack ID](../core-rules/conditions.md): `SLOW`

[Loses duration](../core-rules/conditions.md): end of turn

### Honour mode

[Stack ID](../core-rules/conditions.md): `HASTE`

[Stack priority](../core-rules/conditions.md): 12

## Passive: Slow: Actions

[Slow: Actions](../features/passive/slow-actions.md)

You can't take both an action and a bonus action. If you take an action, you lose a bonus action, and vice versa.

You also can't make more than 1 attack per turn.

## Passive: Slow: Casting

[Slow: Casting](../features/passive/slow-casting.md)

If you cast a spell that costs 1 [Action](../core-rules/resources.md), roll a d20. On 11 or higher, you hang in prepare phase and skip turn. On your next turn you must spend an action point and finish casting. If you don't have an action point, the spell is cancelled.

## Notes

- Blocks the [Reaction](../core-rules/resources.md) resource only. Does not prevent other [Reactions](../core-rules/reactions.md) from being used.

## Bugs

- [Slow: Casting](../features/passive/slow-casting.md) is non-functional and spells cast by slowed creatures will never be delayed.
- [Slow: Actions](../features/passive/slow-actions.md) does not prevent a creature from making multiple attacks unless they somehow become Slowed between attacks on their own turn.

## Sources of Slowed

- [Scroll of Slow](../items/consumables/scroll-of-slow.md)
- [Prey Decelerator](../features/passive/prey-decelerator.md)
- [Bloody Bonesaw](../features/actions/bloody-bonesaw.md)
- [Brutal Servitude](../features/actions/brutal-servitude.md)
- [Chilling Overflow](../features/actions/chilling-overflow.md)
- [Flurry of Moths: Mighty Blinding Swarm](../features/actions/flurry-of-moths-mighty-blinding-swarm.md)
- [Slow](../spells/level-3/slow.md)
- [Wild Magic: Slow](../features/actions/wild-magic-slow.md)
- [Incise Ligaments](../features/actions/incise-ligaments.md)

## Conditions with the same stack ID

Explorer/Balanced/TacticianHonour

Conditions with the [stack ID](../core-rules/conditions.md) `SLOW`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Black Hole](black-hole-condition.md) | • The black hole pulls nearby creatures and deals 3d10+4 [Force](../core-rules/damage-types/force.md) damage. The nearby area is [Difficult Terrain](difficult-terrain.md) and can Slow creatures within it.*[[See: Bugs](black-hole-condition.md)]* |
| [Mindbroken](mindbroken.md) | • Affected entity is Slowed by the Netherbrain's psyche-shattering might. |
| [Mud-Drenched](mud-drenched.md) | • Thick mud halves your [Movement Speed](../core-rules/resources.md), and reduces your [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) by 2. |
| [Slowed](slowed-black-hole.md) | • Affected entity's [Movement Speed](../core-rules/resources.md) is halved, and its [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) are reduced by 2.<br>• The entity can't take [Reactions](../core-rules/resources.md) or make more than 1 attack per turn,*[[See: Bugs](slowed-black-hole.md)]* and can only take either an [Action](../core-rules/resources.md) or a [Bonus Action](../core-rules/resources.md).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](slowed-black-hole.md)]* |
| Slowed | • Affected entity's [Movement Speed](../core-rules/resources.md) is halved, and its [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) are reduced by 2.<br>• The entity can't take [Reactions](../core-rules/resources.md)*[See Notes]* or make more than 1 attack per turn,*[See: Bugs]* and can only take either an [Action](../core-rules/resources.md) or a [Bonus Action](../core-rules/resources.md).<br>• Spells cast might be delayed for 1 turn.*[See: Bugs]* |

Conditions with the [stack ID](../core-rules/conditions.md) `HASTE`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Absorbed Essence: Illasera](absorbed-essence-illasera.md) | • [Sarevok](../creatures/sarevok-anchev.md) is permanently [Hastened](hastened-condition.md) and can't be [Paralysed](paralysed.md), [Restrained](restrained.md), or have his movement speed reduced in any way. |
| [Black Hole](black-hole-condition.md) (Honour mode only) | • The black hole pulls nearby creatures and deals 3d10+4 [Force](../core-rules/damage-types/force.md) damage. The nearby area is [Difficult Terrain](difficult-terrain.md) and can Slow creatures within it.*[[See: Bugs](black-hole-condition.md)]* |
| [Celestial Haste](celestial-haste-condition.md) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](celestial-haste-condition.md)]* and it can take one additional [Action](../core-rules/resources.md) per turn. |
| [Haste Spores](haste-spores-condition.md) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](haste-spores-condition.md)]* and it can take one additional [Action](../core-rules/resources.md) per turn. |
| [Hastened](hastened-condition.md) | • Creature has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](hastened-condition.md)]* and it can take one additional [Action](../core-rules/resources.md) per turn.<br>• When the condition ends, the creature becomes [Lethargic](lethargic.md). |
| [Mind Sanctuary: Haste](mind-sanctuary-haste.md) (Honour mode only) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](mind-sanctuary-haste.md)]* and it can take one additional [Action](../core-rules/resources.md) per turn.<br>• When the condition ends, the creature becomes [Lethargic](lethargic.md).*[[See: Bugs](mind-sanctuary-haste.md)]*<br>• A Hastened creature can not use [Extra Attack](../features/passive/extra-attack.md) with its additional action. |
| [Mindbroken](mindbroken.md) (Honour mode only) | • Affected entity is Slowed by the Netherbrain's psyche-shattering might. |
| [Mud-Drenched](mud-drenched.md) (Honour mode only) | • Thick mud halves your [Movement Speed](../core-rules/resources.md), and reduces your [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) by 2. |
| [Slowed](slowed-black-hole.md) (Honour mode only) | • Affected entity's [Movement Speed](../core-rules/resources.md) is halved, and its [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) are reduced by 2.<br>• The entity can't take [Reactions](../core-rules/resources.md) or make more than 1 attack per turn,*[[See: Bugs](slowed-black-hole.md)]* and can only take either an [Action](../core-rules/resources.md) or a [Bonus Action](../core-rules/resources.md).<br>• Spells cast might be delayed for 1 turn.*[[See: Bugs](slowed-black-hole.md)]* |
| Slowed (Honour mode only) | • Affected entity's [Movement Speed](../core-rules/resources.md) is halved, and its [Armour Class](../core-rules/armour-class.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) are reduced by 2.<br>• The entity can't take [Reactions](../core-rules/resources.md)*[See Notes]* or make more than 1 attack per turn,*[See: Bugs]* and can only take either an [Action](../core-rules/resources.md) or a [Bonus Action](../core-rules/resources.md).<br>• Spells cast might be delayed for 1 turn.*[See: Bugs]* |
| [Sword Spider's Haste](sword-spiders-haste.md) | • Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) is doubled, and it can take one additional [Action](../core-rules/resources.md) per turn. |
