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

> See also: [Horde Breaker (Ranged)](horde-breaker-ranged.md)

**Horde Breaker (Melee)** is a [Hunter](../../classes/subclasses/hunter.md) ranger class action. It allows them to deal damage to an additional nearby target.

## Description

Target two creatures standing close to each other. Attack the first creature and get a free shot at the second.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - AoE: 2 m (7 ft) Radius
  - Recharge: Per turn

## Technical details

UID

`Target_HordeBreaker`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Grants:

- [Horde Breaker Follow-Up (Melee)](horde-breaker-follow-up-melee.md)
- [Horde Breaker Follow-Up (Ranged)](horde-breaker-follow-up-ranged.md)

## Condition: Horde Breaker (source, condition)

**[Horde Breaker](../../conditions/horde-breaker-source-condition.md)**

Duration: 1 turn

- Can attack a second creature close to its first target.

## Condition: Horde Breaker (target, condition)

**[Horde Breaker](../../conditions/horde-breaker-target-condition.md)**

Duration: 1 turn

- Creature is open to a follow-up attack.

## How to learn

Classes:

- Class level 3: [Hunter](../../classes/subclasses/hunter.md)

## Notes

- This action triggers [Extra Attack](../passive/extra-attack.md) and similar features.
- Every creature within 2 m (7 ft) of the target is marked with the [Horde Breaker](../../conditions/horde-breaker-target-condition.md) condition, even if the attack misses. The Hunter is granted one use of Horde Breaker Follow-Up (either [melee](horde-breaker-follow-up-melee.md) or [ranged](horde-breaker-follow-up-ranged.md)) to strike a marked creature as a free action, regardless of whether the initial attack was melee or ranged.
- To make use of Horde Breaker more regularly, a Hunter can use features which reposition enemies closer to each other without costing a whole [Action](../../core-rules/resources.md):
  - [Shove](shove.md)
  - Weapon actions and spells like [Sorrowful Lash](../../spells/level-0/sorrowful-lash.md), [Pushing Attack (Titanstring Bow)](pushing-attack-titanstring-bow.md), and [Absolute Power](absolute-power.md)
  - Class features like [Pushing Attack (Melee)](pushing-attack-melee.md), [Mobile Flourish (Melee)](mobile-flourish-melee.md), [Flurry of Blows: Push](flurry-of-blows-push.md), and [Boot of the Giants](boot-of-the-giants.md)

## Bugs

- Some features and equipment that would normally affect the initial Horde Breaker target might instead trigger on a random creature within the Horde Breaker AoE. The game appears to use some kind of alphabetical order to arrange targets in the Horde Breaker AoE and decide who will be affected. This is known to happen with [Sneak Attack (Melee)](sneak-attack-melee.md), [Sneak Attack (Ranged)](sneak-attack-ranged.md), [Ability Drain](../illithid-powers/ability-drain.md), [Divine Strike: Weapon](divine-strike-weapon.md), and [Luck of the Far Realms](../illithid-powers/luck-of-the-far-realms.md).
- As Horde Breaker adds the [Horde Breaker](../../conditions/horde-breaker-target-condition.md) condition to targets, equipment requiring the application of a condition will always be activated. This is the case for the [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md) and [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md). The [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md) trigger *twice*, and can trigger even more times if the attack activates certain other features such as [Mortal Reminder](../passive/mortal-reminder.md) and [Radiant Shockwave](radiant-shockwave.md). As described above, the Boots of Stormy Clamour and Coldbrim Hat can add conditions to unexpected targets within the Horde Breaker AoE.
- Despite seeming like a single-target attack, Horde Breaker actually rolls "invisible attacks" (i.e. not displayed in the combat log) against all enemies in the AoE, and the game then evaluates their results (i.e. hit, miss, or critical hit). Most of the time, these attack rolls do nothing, as most game abilities require damage to trigger secondary effects. However, there are some features and equipment that do not require damage to be activated – Horde Breaker will trigger these effects on all targets within its area of effect.
  - Weapons forcing enemies to roll saving throws to avoid receiving a condition when hit by Horde Breaker's invisible attack:
    - – [Vision of the Absolute](../../equipment/weapons/vision-of-the-absolute.md) ([Blinded](../../conditions/blinded.md))
    - – [Bow of the Banshee](../../equipment/weapons/bow-of-the-banshee.md) ([Frightened](../../conditions/frightened.md))
    - – [Sussur Greatsword](../../equipment/weapons/sussur-greatsword.md) ([Silenced](../../conditions/silenced.md))
    - – [Staff of the Ram](../../equipment/weapons/staff-of-the-ram.md) ([Stunned](../../conditions/stunned.md), limited to 1 enemy/turn)
    - – [Twisted Oak Crook](../../equipment/weapons/twisted-oak-crook.md) ([Entangled](../../conditions/entangled.md))
    - – [The Baneful](../../equipment/weapons/the-baneful.md) ([Bane](../../conditions/bane-condition.md), if bound)
    - As opposed to the above weapons, a Horde Breaker attack using [The Watcher's Guide](../../equipment/weapons/the-watchers-guide.md) adds [True Strike](../../conditions/true-strike-condition.md) to all enemies which the invisible attack *misses*.
    - This behaviour may be undesirable, for example, the [Unseen Menace](../../equipment/weapons/unseen-menace.md) loses [Invisible Weapon](../../conditions/invisible-weapon-condition.md), thus losing advantage on attack rolls, if an invisible attack misses. Since more attack rolls are made, the chance of losing this condition is greater than when Horde Breaker is not used.
  - Some weapons are capable of dealing actual damage to multiple characters through invisible attacks when using Horde Breaker, additionally causing any damaged character to be affected by rider effects, such as [coatings](../../items/consumables/coatings.md):
    - [Rat Bat](../../equipment/weapons/rat-bat.md), [Shortsword of First Blood](../../equipment/weapons/shortsword-of-first-blood.md), and weapons using the [Prepare](prepare.md) action affect all targets in the AoE (the last two do not work in [Honour Mode](../../core-rules/difficulty.md)).
    - [Duellist's Prerogative](../../equipment/weapons/duellists-prerogative.md) hits up to two extra targets via the [Withering Cut](../passive/withering-cut.md) reaction.
    - Weapons using the [Tenacity](../passive/tenacity.md) reaction can affect one additional target on a miss.
    - [Valiant Damage](valiant-damage.md) can damage one additional target, and [Divine Smite](divine-smite.md) can damage multiple targets with the same attack (by expending multiple spell slots). These features can be used with any weapon, or they can be combined with the weapons above.
  - There are also some non-damaging features capable of triggering once per target in the Horde Breaker AoE, depending on the result of the invisible attack roll:
    - On any result: [Bladesong Healing Charge](../../conditions/bladesong-healing-charge.md), [Aspect of the Beast: Wolverine](../passive/aspect-of-the-beast-wolverine.md), [Mobile: Evade Opportunity Attack](../passive/mobile-evade-opportunity-attack.md), and [Fancy Footwork](../passive/fancy-footwork.md)
    - On hit: [Perilous Stakes](../illithid-powers/perilous-stakes.md), [Inquisitor's Might](inquisitors-might.md) ([Daze](../../conditions/dazed.md) only), and [Hexed Weapon](../../conditions/hexed-weapon.md) (as well as the effects of [Hexblade's Curse](../../conditions/hexblades-curse-condition.md))
    - On critical: [Mortal Reminder](../passive/mortal-reminder.md) and [Great Weapon Master: Bonus Attack](../passive/great-weapon-master-bonus-attack.md)
- Due to a bug with condition checking, Horde Breaker may be disabled on the turn after use. A character moving any distance or repositioning the Horde Breaker icon (on the hotbar for keyboard and mouse or on a radial wheel for controller) causes the game to recheck whether Horde Breaker can be used and re-enable it.
