---
id: horde-breaker-melee
title_en: Horde Breaker (Melee)
section: features/actions
source_url: https://bg3.wiki/wiki/Horde_Breaker_(Melee)
source_revision: 448948
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee weapon attacks
- Actions
- Bugs
uids:
- Target_HordeBreaker
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'AoE: 2 m (7 ft) Radius'
  - 'Recharge: Per turn'
---

# Horde Breaker (Melee)

> See also: [Horde Breaker (Ranged)](https://bg3.wiki/wiki/Horde_Breaker_(Ranged))

**Horde Breaker (Melee)** is a [Hunter](https://bg3.wiki/wiki/Hunter) ranger class action. It allows them to deal damage to an additional nearby target.

## Description

Target two creatures standing close to each other. Attack the first creature and get a free shot at the second.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage**: Normal weapon damage
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: Normal weapon range
  - AoE: 2 m (7 ft) Radius
  - Recharge: Per turn

## Technical details

UID

`Target_HordeBreaker`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Grants:

- [Horde Breaker Follow-Up (Melee)](https://bg3.wiki/wiki/Horde_Breaker_Follow-Up_(Melee))
- [Horde Breaker Follow-Up (Ranged)](https://bg3.wiki/wiki/Horde_Breaker_Follow-Up_(Ranged))

## Condition: Horde Breaker (source, condition)

**[Horde Breaker](https://bg3.wiki/wiki/Horde_Breaker_(source,_condition))**

Duration: 1 turn

- Can attack a second creature close to its first target.

## Condition: Horde Breaker (target, condition)

**[Horde Breaker](https://bg3.wiki/wiki/Horde_Breaker_(target,_condition))**

Duration: 1 turn

- Creature is open to a follow-up attack.

## How to learn

Classes:

- Class level 3: [Hunter](https://bg3.wiki/wiki/Hunter)

## Notes

- This action triggers [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) and similar features.
- Every creature within 2 m (7 ft) of the target is marked with the [Horde Breaker](https://bg3.wiki/wiki/Horde_Breaker_(target,_condition)) condition, even if the attack misses. The Hunter is granted one use of Horde Breaker Follow-Up (either [melee](https://bg3.wiki/wiki/Horde_Breaker_Follow-Up_(Melee)) or [ranged](https://bg3.wiki/wiki/Horde_Breaker_Follow-Up_(Ranged))) to strike a marked creature as a free action, regardless of whether the initial attack was melee or ranged.
- To make use of Horde Breaker more regularly, a Hunter can use features which reposition enemies closer to each other without costing a whole [Action](https://bg3.wiki/wiki/Resources#Action):
  - [Shove](https://bg3.wiki/wiki/Shove)
  - Weapon actions and spells like [Sorrowful Lash](https://bg3.wiki/wiki/Sorrowful_Lash), [Pushing Attack (Titanstring Bow)](https://bg3.wiki/wiki/Pushing_Attack_(Titanstring_Bow)), and [Absolute Power](https://bg3.wiki/wiki/Absolute_Power)
  - Class features like [Pushing Attack (Melee)](https://bg3.wiki/wiki/Pushing_Attack_(Melee)), [Mobile Flourish (Melee)](https://bg3.wiki/wiki/Mobile_Flourish_(Melee)), [Flurry of Blows: Push](https://bg3.wiki/wiki/Flurry_of_Blows:_Push), and [Boot of the Giants](https://bg3.wiki/wiki/Boot_of_the_Giants)

## Bugs

- Some features and equipment that would normally affect the initial Horde Breaker target might instead trigger on a random creature within the Horde Breaker AoE. The game appears to use some kind of alphabetical order to arrange targets in the Horde Breaker AoE and decide who will be affected. This is known to happen with [Sneak Attack (Melee)](https://bg3.wiki/wiki/Sneak_Attack_(Melee)), [Sneak Attack (Ranged)](https://bg3.wiki/wiki/Sneak_Attack_(Ranged)), [Ability Drain](https://bg3.wiki/wiki/Ability_Drain), [Divine Strike: Weapon](https://bg3.wiki/wiki/Divine_Strike:_Weapon), and [Luck of the Far Realms](https://bg3.wiki/wiki/Luck_of_the_Far_Realms).
- As Horde Breaker adds the [Horde Breaker](https://bg3.wiki/wiki/Horde_Breaker_(target,_condition)) condition to targets, equipment requiring the application of a condition will always be activated. This is the case for the [Diadem of Arcane Synergy](https://bg3.wiki/wiki/Diadem_of_Arcane_Synergy) and [Coldbrim Hat](https://bg3.wiki/wiki/Coldbrim_Hat). The [Boots of Stormy Clamour](https://bg3.wiki/wiki/Boots_of_Stormy_Clamour) trigger *twice*, and can trigger even more times if the attack activates certain other features such as [Mortal Reminder](https://bg3.wiki/wiki/Mortal_Reminder) and [Radiant Shockwave](https://bg3.wiki/wiki/Radiant_Shockwave). As described above, the Boots of Stormy Clamour and Coldbrim Hat can add conditions to unexpected targets within the Horde Breaker AoE.
- Despite seeming like a single-target attack, Horde Breaker actually rolls "invisible attacks" (i.e. not displayed in the combat log) against all enemies in the AoE, and the game then evaluates their results (i.e. hit, miss, or critical hit). Most of the time, these attack rolls do nothing, as most game abilities require damage to trigger secondary effects. However, there are some features and equipment that do not require damage to be activated – Horde Breaker will trigger these effects on all targets within its area of effect.
  - Weapons forcing enemies to roll saving throws to avoid receiving a condition when hit by Horde Breaker's invisible attack:
    - – [Vision of the Absolute](https://bg3.wiki/wiki/Vision_of_the_Absolute) ([Blinded](https://bg3.wiki/wiki/Blinded))
    - – [Bow of the Banshee](https://bg3.wiki/wiki/Bow_of_the_Banshee) ([Frightened](https://bg3.wiki/wiki/Frightened))
    - – [Sussur Greatsword](https://bg3.wiki/wiki/Sussur_Greatsword) ([Silenced](https://bg3.wiki/wiki/Silenced))
    - – [Staff of the Ram](https://bg3.wiki/wiki/Staff_of_the_Ram) ([Stunned](https://bg3.wiki/wiki/Stunned), limited to 1 enemy/turn)
    - – [Twisted Oak Crook](https://bg3.wiki/wiki/Twisted_Oak_Crook) ([Entangled](https://bg3.wiki/wiki/Entangled))
    - – [The Baneful](https://bg3.wiki/wiki/The_Baneful) ([Bane](https://bg3.wiki/wiki/Bane_(condition)), if bound)
    - As opposed to the above weapons, a Horde Breaker attack using [The Watcher's Guide](https://bg3.wiki/wiki/The_Watcher%27s_Guide) adds [True Strike](https://bg3.wiki/wiki/True_Strike_(condition)) to all enemies which the invisible attack *misses*.
    - This behaviour may be undesirable, for example, the [Unseen Menace](https://bg3.wiki/wiki/Unseen_Menace) loses [Invisible Weapon](https://bg3.wiki/wiki/Invisible_Weapon_(condition)), thus losing advantage on attack rolls, if an invisible attack misses. Since more attack rolls are made, the chance of losing this condition is greater than when Horde Breaker is not used.
  - Some weapons are capable of dealing actual damage to multiple characters through invisible attacks when using Horde Breaker, additionally causing any damaged character to be affected by rider effects, such as [coatings](https://bg3.wiki/wiki/Coatings):
    - [Rat Bat](https://bg3.wiki/wiki/Rat_Bat), [Shortsword of First Blood](https://bg3.wiki/wiki/Shortsword_of_First_Blood), and weapons using the [Prepare](https://bg3.wiki/wiki/Prepare) action affect all targets in the AoE (the last two do not work in [Honour Mode](https://bg3.wiki/wiki/Honour_Mode)).
    - [Duellist's Prerogative](https://bg3.wiki/wiki/Duellist%27s_Prerogative) hits up to two extra targets via the [Withering Cut](https://bg3.wiki/wiki/Withering_Cut) reaction.
    - Weapons using the [Tenacity](https://bg3.wiki/wiki/Tenacity) reaction can affect one additional target on a miss.
    - [Valiant Damage](https://bg3.wiki/wiki/Valiant_Damage) can damage one additional target, and [Divine Smite](https://bg3.wiki/wiki/Divine_Smite) can damage multiple targets with the same attack (by expending multiple spell slots). These features can be used with any weapon, or they can be combined with the weapons above.
  - There are also some non-damaging features capable of triggering once per target in the Horde Breaker AoE, depending on the result of the invisible attack roll:
    - On any result: [Bladesong Healing Charge](https://bg3.wiki/wiki/Bladesong_Healing_Charge), [Aspect of the Beast: Wolverine](https://bg3.wiki/wiki/Aspect_of_the_Beast:_Wolverine), [Mobile: Evade Opportunity Attack](https://bg3.wiki/wiki/Mobile:_Evade_Opportunity_Attack), and [Fancy Footwork](https://bg3.wiki/wiki/Fancy_Footwork)
    - On hit: [Perilous Stakes](https://bg3.wiki/wiki/Perilous_Stakes), [Inquisitor's Might](https://bg3.wiki/wiki/Inquisitor%27s_Might) ([Daze](https://bg3.wiki/wiki/Dazed) only), and [Hexed Weapon](https://bg3.wiki/wiki/Hexed_Weapon) (as well as the effects of [Hexblade's Curse](https://bg3.wiki/wiki/Hexblade%27s_Curse_(condition)))
    - On critical: [Mortal Reminder](https://bg3.wiki/wiki/Mortal_Reminder) and [Great Weapon Master: Bonus Attack](https://bg3.wiki/wiki/Great_Weapon_Master:_Bonus_Attack)
- Due to a bug with condition checking, Horde Breaker may be disabled on the turn after use. A character moving any distance or repositioning the Horde Breaker icon (on the hotbar for keyboard and mouse or on a radial wheel for controller) causes the game to recheck whether Horde Breaker can be used and re-enable it.
