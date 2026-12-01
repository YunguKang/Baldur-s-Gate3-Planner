---
id: falling-damage
title_en: Falling damage
section: core-rules
source_url: https://bg3.wiki/wiki/Falling_damage
source_revision: 439264
source_lastmod: '2026-11-22T05:42:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
- Sources of Bludgeoning damage
---

# Falling damage

**Falling damage** is the [Damage](damage.md) a creature suffers to their [Hit points](hit-points.md), in the form of [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) damage, when they fall a sufficient distance. Falling damage is most commonly caused by [Jumping](../features/actions/jump.md) from heights, being [Shoved](../features/actions/shove.md) or [Thrown](../features/actions/throw.md) from them, or being pushed from them by spells and abilities with knockback[note 1]. Falling damage scales with the height of the fall and can additionally cause creatures to be knocked prone if the fall is high enough.

## Falling damage calculation

*Baldur's Gate 3* does not use the standard D&D 5e ruleset for falling damage, in which creatures take 1d6 damage for every 10ft they fall.[1] Instead it uses its own formula in which the damage is consistent and scales more discretely as the height of the fall increases. The calculations used in the game seem to involve a lot of rounding, so the exact damage taken may not always perfectly match what you would expect from calculating it.

The amount of damage taken from falls scales linearly based on the height of the fall, dealing a percentage of the creature’s maximum health (including [Temporary Hit Points](https://bg3.wiki/wiki/Temporary_Hit_Points)):

- Falls of less than 4 m (13 ft) deal no damage.
- Falls over 4 m (13 ft) deal damage starting at 2% of the creature’s maximum health and increasing by an additional 1% for every additional 0.2m fallen. The exact formula based on extensive experimentation seems to be:

Fall damage=(Maximum HP+Temporary HP)×(Height−4)17+1for Height≥4m

- Without any damage resistance modifiers, a fall of just shy of 21 m (70 ft) will be lethal even from full HP. A fall into a chasm or outside of the playable game area will always be lethal.
- Creatures using [Displace](https://bg3.wiki/wiki/Displace) will cause and additional 1d8 [Psychic](https://bg3.wiki/wiki/Psychic) damage to any creature that takes falling damage as a result of their actions.
- If the fall is caused by one creature throwing or shoving another, instead of from a jump, then certain damage affecting items or conditions will also be added to the falling damage, such as [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges) or the [Callous Glow Ring](https://bg3.wiki/wiki/Callous_Glow_Ring).[2] These damage bonuses are applied even if the creature receiving the fall damage has the item or condition.

When jumping from a height great enough to deal damage, a tooltip will display the damage the creature will suffer if they jump to the targeted location. If the damage would be sufficient to kill the creature the text "Dead" will be displayed instead. This tooltip will accurately show the reduced damage from resistance to falling damage but will still incorrectly show the full damage amount for creatures resistant to bludgeoning damage. Any additional damage from displace or other effects will never be included in this tooltip, nor will flat damage reduction from features like [Heavy Armour Master](https://bg3.wiki/wiki/Heavy_Armour_Master). This tooltip will always suggest that a creature may be knocked prone by the fall, even if the fall is not high enough.

### Prone

Falls can also cause creatures to be knocked [Prone](../conditions/prone.md) when they land. A fall will always cause a creature to be knocked prone if it deals more than 25% of their maximum HP[3], meaning falls of around 8m / 27ft for characters without resistance to falling damage or 12.3m / 40ft for creatures with resistance to falling damage. Creatures that are resistant to bludgeoning damage but not falling damage specifically will still be knocked prone from falls of 8m / 27ft despite receiving only 12.5% of their maximum HP in damage. Similarly, flat damage reduction does not affect the threshold.

### Example

A creature that falls from a height of 5.4m / 17.7ft, with no resistance to falling damage, would be expected to take damage equal to 2% of their max health + 1% for every additional 0.2m / 0.6ft of height after damage begins, in this case giving us 2% + 7% or around 9% of a creatures max hit points from a 5.4m / 17.7ft fall. As the fall was less than 8m / 27ft, the creature will not fall prone. If the fall was caused by a shove or throw and either creature is wearing the [Callous Glow Ring](https://bg3.wiki/wiki/Callous_Glow_Ring) then the creature that falls will also suffer an additional 2 radiant damage.

## Falling damage resistance and immunity

There are numerous sources of [Resistance](https://bg3.wiki/wiki/Resistance) and [Immunity](https://bg3.wiki/wiki/Immunity) to fall damage, some temporary from spells and consumables and some permanent from certain class or passive features.

Any source of resistance to bludgeoning damage will grant the creature resistance to falling damage and passive features such as [Magical Plate](https://bg3.wiki/wiki/Magical_Plate) will also reduce the damage, but in addition there are also sources that specifically provide resistance or immunity to only falling damage. If a creature has both resistance to bludgeoning and falling damage these effects will stack, granting a 75% reduction in the falling damage they recieve. Resistance to falling damage is not listed in the resistance section of a creature's character sheet and instead can only be seen in its list of notable features.

### Sources of resistance

- [Second-Story Work: Falling](https://bg3.wiki/wiki/Second-Story_Work:_Falling): Class feature granted to rogues at level 3 if they choose the [Thief](https://bg3.wiki/wiki/Thief) subclass.[4]
- [Slow Fall](https://bg3.wiki/wiki/Slow_Fall): Reaction granted to monks at level 4.
- [Aspect of the Beast: Chimpanzee](https://bg3.wiki/wiki/Aspect_of_the_Beast:_Chimpanzee): Class feature that can be taken by barbarians at level 6 or 10 if they chose the [Wildheart](../classes/subclasses/wildheart.md) subclass.
- [Cat's Grace](https://bg3.wiki/wiki/Cat's_Grace): Variant of [Enhance Ability](https://bg3.wiki/wiki/Enhance_Ability) availiable to bards, clerics, druids, and sorcerers at level 3 or from [The Graceful Cloth](https://bg3.wiki/wiki/The_Graceful_Cloth).
- [Feline Fall](https://bg3.wiki/wiki/Feline_Fall): Passive feature unique to [Cats](https://bg3.wiki/wiki/Cat).
- [Wild Shape: Cat](https://bg3.wiki/wiki/Wild_Shape:_Cat_(condition)): Cat wildshape

### Sources of immunity

- [Feather Fall](https://bg3.wiki/wiki/Feather_Fall_(condition)): Condition granted by [Feather Fall](https://bg3.wiki/wiki/Feather_Fall), [Potion of Feather Fall](https://bg3.wiki/wiki/Potion_of_Feather_Fall), [Scroll of Feather Fall](https://bg3.wiki/wiki/Scroll_of_Feather_Fall), and [Corvid Token](https://bg3.wiki/wiki/Corvid_Token).
- [Web](https://bg3.wiki/wiki/Web): Landing in the [Web](https://bg3.wiki/wiki/Web_(surface)) surface created by this spell nullifies all fall damage from any height.
- [Veil of the Wind](https://bg3.wiki/wiki/Veil_of_the_Wind): Passive feature granted by [Nyrulna](https://bg3.wiki/wiki/Nyrulna).
- [Astral Gravity](https://bg3.wiki/wiki/Astral_Gravity): Condition granted in the [Astral Plane](https://bg3.wiki/wiki/Astral_Plane) and the [Shadowfell](https://bg3.wiki/wiki/Shadowfell).
- [Unearthly](https://bg3.wiki/wiki/Unearthly): Passive feature unique to [Poltergeists](https://bg3.wiki/wiki/Poltergeist).
- [Wild Shape: Dire Raven](https://bg3.wiki/wiki/Wild_Shape:_Dire_Raven_(condition)): Dire raven wild shape.
- [Wild Shape: Giant Spider](https://bg3.wiki/wiki/Wild_Shape:_Giant_Spider_(condition)): Giant spider wild shape.

## Crushing damage

Entities (objects or creatures) hit by a falling entity will receive crushing damage if the falling entity weighs at least 0.5 kg (1 lb) and it falls from a height of at least 4 m (13 ft),[5] according to the following formula, where Weight is given in grams,[6] Fall Height in meters, and round() rounds to the nearest integer:

Crushing damage=round((Weight⋅0.000005+1)⋅Fall Height−1)

## Achievements

- **Shove Off**: Kill a creature with falling damage.

## Notes and references

1. ↑ The abilities which can cause fall damage have the [AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)) spell flag.

1. ↑ [https://www.dndbeyond.com/sources/basic-rules/adventuring#Falling](https://www.dndbeyond.com/sources/basic-rules/adventuring#Falling)
2. ↑ This extra damage is only added from passives or conditions that use DamageBonus() but do not require the source to be an unarmed, weapon, or spell attack to trigger.[*verify*]
3. ↑ This value is determined by `FallDamagePronePercent` defined in `Public/Shared/Stats/Generated/Data/Data.txt`
4. ↑ Second-Story Work appears to incorrectly reduce falling damage by 75% instead of 50%, however this does not increase the distance you can fall without being knocked prone beyond that of regular resistance.
5. ↑ This is determined by `FallImpactMinWeight` and `FallDamageMinimumDistance`, defined in `Public/Shared/Stats/Generated/Data/Data.txt`.
6. ↑ This parameter is determined by `FallImpactConstant`, defined in `Public/Shared/Stats/Generated/Data/Data.txt`.
