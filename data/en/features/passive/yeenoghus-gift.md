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

Hitting an enemy with this weapon heals the wielder for 1d6 [Hit Points](https://bg3.wiki/wiki/Hit_points) - but they can go [Mad](https://bg3.wiki/wiki/Madness) if they don't continue hitting an enemy each turn.

Healing through this item doesn't trigger other passives that react to healing.

## Technical details

UID

`PLA_ConflictedFlind_Flail_Broken_Passive`

Stats functor context: `OnDamage`

## Condition: Yeenoghu's Blessing

**[Yeenoghu's Blessing](https://bg3.wiki/wiki/Yeenoghu%27s_Blessing)**

Duration: 1 turn

- Indulged its lust for violence.
- [Yeenoghu's Gift](https://bg3.wiki/wiki/Yeenoghu%27s_Gift_(Passive_Feature)) won't turn the affected creature [Mad](https://bg3.wiki/wiki/Madness).

## Condition: Yeenoghu's Gift

**[Yeenoghu's Gift](https://bg3.wiki/wiki/Yeenoghu%27s_Gift_(condition))**

Duration: 6 turns

- Famished for slaughter.
- Affected entity can go [Mad](https://bg3.wiki/wiki/Madness) for 2 turns if it doesn't deal damage to an enemy by the end of its turn.

## How to learn

Granted by the weapons:

- [Shattered Flail](https://bg3.wiki/wiki/Shattered_Flail)

## Notes

- After hitting a creature with the [Shattered Flail](https://bg3.wiki/wiki/Shattered_Flail), the wielder gains **Yeenoghu's Gift** for 6 turns. For the duration, they must succeed a [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 10 [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) at the end of any turn on which they do not hit an enemy with a melee weapon attack using the Shattered Flail, or go **Mad** for 1 turn.
  - The [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) rolls made by the wielder of this weapon do not appear in the combat log, but they are in fact being rolled at the end of each turn where the wielder *does not damage an enemy with a melee weapon attack using the Shattered Flail*.
  - The duration of **Yeenoghu's Gift** is not refreshed by hitting enemies again; it only lasts the base 6 turns, after which it can be re-applied.
- While **Mad**, the wielder is uncontrollably hostile to all nearby creatures, including allies, and uses any and all tools at their disposal to inflict harm. This could include using powerful [Ammunition](https://bg3.wiki/wiki/Ammunition) or [Consumables](https://bg3.wiki/wiki/Consumables) from their inventory, casting high level [Spells](https://bg3.wiki/wiki/Spell), or [shoving](https://bg3.wiki/wiki/Shove) allies to their deaths.
- Although the combat log states "Tav healed self...", this healing does *not* trigger other items which activate on the character's healing such as [Boots of Aid and Comfort](https://bg3.wiki/wiki/Boots_of_Aid_and_Comfort), [The Whispering Promise](https://bg3.wiki/wiki/The_Whispering_Promise) or [Broodmother's Revenge](https://bg3.wiki/wiki/Broodmother%27s_Revenge).
- The wielder is healed upon *each instance of damage*. This means that in the case of attacks which deal multiple damage types, such as [Booming Blade](https://bg3.wiki/wiki/Booming_Blade) and [Divine Smite](https://bg3.wiki/wiki/Divine_Smite) (as well as other [Smite](https://bg3.wiki/wiki/Smite) spells), or in the case of attacks which damage multiple targets, such as [Slashing Flourish (Melee)](https://bg3.wiki/wiki/Slashing_Flourish_(Melee)), the wielder is healed multiple times.
- Throwing the Shattered Flail does not trigger healing, grant Yeenoghu's Gift, nor grant Yeenoghu's Blessing.

## Bugs

- In order to obtain Yeenoghu's Gift, it is necessary to deal damage to an enemy with a melee weapon attack using the [Shattered Flail](https://bg3.wiki/wiki/Shattered_Flail). Despite this, the descriptions of both the Shattered Flail and Yeenoghu's Gift state that it is only necessary to hit or deal damage to an enemy (respectively).
