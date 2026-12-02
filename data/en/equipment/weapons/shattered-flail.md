---
id: shattered-flail
title_en: Shattered Flail
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Shattered_Flail
source_revision: 423121
source_lastmod: '2026-11-30T03:35:41Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon pages with galleries
- Bugs
- Equipment
- Weapons
- Melee weapons
- Simple weapons
- Maces
- Rare items
- Sources of Bludgeoning damage
- Sources of healing
- Self-Heal set
uids:
- UNI_PLA_ConflictedFlind_Flail_Broken
- 8a527abd-a2ff-4267-a067-d26bdf6742ee
- PLA_ConflictedFlind_Flail_Broken
properties:
  Damage: 1d6 + 2 (3~8) + Strength modifier Bludgeoning
  Details:
  - Maces
  - 'Rarity: Rare'
  - 'Enchantment: + 2'
  - One-Handed
  - Dippable
  - Consumable by Gale
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 1.8 kg (3.6 lb)'
  - 'Price: 190 gp'
  - UID UNI_PLA_ConflictedFlind_Flail_Broken UUID 8a527abd-a2ff-4267-a067-d26bdf6742ee Stats PLA_ConflictedFlind_Flail_Broken
---

# Shattered Flail

Shattered Flail is a rare +2 [Mace](../other/maces.md) that heals the wielder when they hit an enemy - at the cost of potentially going [mad](../../conditions/madness.md) when they stop attacking.

A bundle of bones and blood - and a soul-piercing demonic presence - is all that remains of the Flind's flail. It would make a decent mace with a particularly nasty bite.

## Properties

- **Damage**: 1d6 + 2 (3~8) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [Maces](../other/maces.md)
  - Rarity: Rare
  - Enchantment: **+ 2**
  - One-Handed
  - [Dippable](../../features/actions/dip.md)
  - [Consumable](https://bg3.wiki/wiki/List_of_Items_consumable_by_Gale) by [Gale](https://bg3.wiki/wiki/Gale)
  - Melee: 1.5 m (5 ft)
  - Weight: 1.8 kg (3.6 lb)
  - Price: 190 gp
  - UID `UNI_PLA_ConflictedFlind_Flail_Broken` UUID `8a527abd-a2ff-4267-a067-d26bdf6742ee` Stats `PLA_ConflictedFlind_Flail_Broken`

### Special

**The holder of this item gains:**

- **[Yeenoghu's Gift](../../features/passive/yeenoghus-gift.md)**: Hitting an enemy with this weapon heals the wielder for 1d6 [Hit Points](../../core-rules/hit-points.md) - but they can go [Mad](../../conditions/madness.md) if they don't continue hitting an enemy each turn. Healing through this item doesn't trigger other passives that react to healing.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Concussive Smash](../../features/actions/concussive-smash.md) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [The Risen Road](../../locations/the-risen-road.md) X: 33 Y: 597: Carried by [Flind](../../creatures/flind.md), who leads a group of [Gnolls](../../races/gnoll.md) in attacking the remaining occupants of the Zhentarim caravan

## Notes

*Notes included from [Yeenoghu's Gift](../../features/passive/yeenoghus-gift.md):*

- After hitting a creature with the Shattered Flail, the wielder gains **Yeenoghu's Gift** for 6 turns. For the duration, they must succeed a [DC](../../core-rules/dice-rolls.md) 10 [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md) at the end of any turn on which they do not hit an enemy with a melee weapon attack using the Shattered Flail, or go **Mad** for 1 turn.
  - The [Saving Throw](../../core-rules/saving-throws.md) rolls made by the wielder of this weapon do not appear in the combat log, but they are in fact being rolled at the end of each turn where the wielder *does not damage an enemy with a melee weapon attack using the Shattered Flail*.
  - The duration of **Yeenoghu's Gift** is not refreshed by hitting enemies again; it only lasts the base 6 turns, after which it can be re-applied.
- While **Mad**, the wielder is uncontrollably hostile to all nearby creatures, including allies, and uses any and all tools at their disposal to inflict harm. This could include using powerful [Ammunition](https://bg3.wiki/wiki/Ammunition) or [Consumables](../../items/consumables/consumables.md) from their inventory, casting high level [Spells](../../spells/spells.md), or [shoving](../../features/actions/shove.md) allies to their deaths.
- Although the combat log states "Tav healed self...", this healing does *not* trigger other items which activate on the character's healing such as [Boots of Aid and Comfort](../footwear/boots-of-aid-and-comfort.md), [The Whispering Promise](../rings/the-whispering-promise.md) or [Broodmother's Revenge](../amulets/broodmothers-revenge.md).
- The wielder is healed upon *each instance of damage*. This means that in the case of attacks which deal multiple damage types, such as [Booming Blade](../../spells/level-0/booming-blade.md) and [Divine Smite](../../features/actions/divine-smite.md) (as well as other [Smite](../../spells/other/smite.md) spells), or in the case of attacks which damage multiple targets, such as [Slashing Flourish (Melee)](../../features/actions/slashing-flourish-melee.md), the wielder is healed multiple times.
- Throwing the Shattered Flail does not trigger healing, grant Yeenoghu's Gift, nor grant Yeenoghu's Blessing.

## Bugs

*Bugs included from [Yeenoghu's Gift](../../features/passive/yeenoghus-gift.md):*

- In order to obtain Yeenoghu's Gift, it is necessary to deal damage to an enemy with a melee weapon attack using the Shattered Flail. Despite this, the descriptions of both the Shattered Flail and Yeenoghu's Gift state that it is only necessary to hit or deal damage to an enemy (respectively).
