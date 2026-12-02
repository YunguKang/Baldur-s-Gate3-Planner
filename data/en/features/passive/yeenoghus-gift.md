---
id: yeenoghus-gift
title_en: Yeenoghu's Gift
section: features/passive
source_url: https://bg3.wiki/wiki/Yeenoghu's_Gift
source_revision: 438853
source_lastmod: '2026-11-28T13:23:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- PLA_ConflictedFlind_Flail_Broken_Passive
---

# Yeenoghu's Gift

**[Yeenoghu's](https://forgottenrealms.fandom.com/wiki/Yeenoghu) Gift** is a passive feature which requires the wielder continue attacking or go mad.

## Description

Hitting an enemy with this weapon heals the wielder for 1d6 [Hit Points](../../core-rules/hit-points.md) - but they can go [Mad](../../conditions/madness.md) if they don't continue hitting an enemy each turn.

Healing through this item doesn't trigger other passives that react to healing.

## Technical details

UID

`PLA_ConflictedFlind_Flail_Broken_Passive`

Stats functor context: `OnDamage`

## Condition: Yeenoghu's Blessing

**[Yeenoghu's Blessing](https://bg3.wiki/wiki/Yeenoghu's_Blessing)**

Duration: 1 turn

- Indulged its lust for violence.
- [Yeenoghu's Gift](https://bg3.wiki/wiki/Yeenoghu's_Gift_(Passive_Feature)) won't turn the affected creature [Mad](../../conditions/madness.md).

## Condition: Yeenoghu's Gift

**[Yeenoghu's Gift](https://bg3.wiki/wiki/Yeenoghu's_Gift_(condition))**

Duration: 6 turns

- Famished for slaughter.
- Affected entity can go [Mad](../../conditions/madness.md) for 2 turns if it doesn't deal damage to an enemy by the end of its turn.

## How to learn

Granted by the weapons:

- [Shattered Flail](../../equipment/weapons/shattered-flail.md)

## Notes

- After hitting a creature with the [Shattered Flail](../../equipment/weapons/shattered-flail.md), the wielder gains **Yeenoghu's Gift** for 6 turns. For the duration, they must succeed a [DC](../../core-rules/dice-rolls.md) 10 [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md) at the end of any turn on which they do not hit an enemy with a melee weapon attack using the Shattered Flail, or go **Mad** for 1 turn.
  - The [Saving Throw](../../core-rules/saving-throws.md) rolls made by the wielder of this weapon do not appear in the combat log, but they are in fact being rolled at the end of each turn where the wielder *does not damage an enemy with a melee weapon attack using the Shattered Flail*.
  - The duration of **Yeenoghu's Gift** is not refreshed by hitting enemies again; it only lasts the base 6 turns, after which it can be re-applied.
- While **Mad**, the wielder is uncontrollably hostile to all nearby creatures, including allies, and uses any and all tools at their disposal to inflict harm. This could include using powerful [Ammunition](https://bg3.wiki/wiki/Ammunition) or [Consumables](../../items/consumables/consumables.md) from their inventory, casting high level [Spells](../../spells/spells.md), or [shoving](../actions/shove.md) allies to their deaths.
- Although the combat log states "Tav healed self...", this healing does *not* trigger other items which activate on the character's healing such as [Boots of Aid and Comfort](../../equipment/footwear/boots-of-aid-and-comfort.md), [The Whispering Promise](../../equipment/rings/the-whispering-promise.md) or [Broodmother's Revenge](../../equipment/amulets/broodmothers-revenge.md).
- The wielder is healed upon *each instance of damage*. This means that in the case of attacks which deal multiple damage types, such as [Booming Blade](../../spells/level-0/booming-blade.md) and [Divine Smite](../actions/divine-smite.md) (as well as other [Smite](../../spells/other/smite.md) spells), or in the case of attacks which damage multiple targets, such as [Slashing Flourish (Melee)](../actions/slashing-flourish-melee.md), the wielder is healed multiple times.
- Throwing the Shattered Flail does not trigger healing, grant Yeenoghu's Gift, nor grant Yeenoghu's Blessing.

## Bugs

- In order to obtain Yeenoghu's Gift, it is necessary to deal damage to an enemy with a melee weapon attack using the [Shattered Flail](../../equipment/weapons/shattered-flail.md). Despite this, the descriptions of both the Shattered Flail and Yeenoghu's Gift state that it is only necessary to hit or deal damage to an enemy (respectively).
