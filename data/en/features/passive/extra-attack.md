---
id: extra-attack
title_en: Extra Attack
section: features/passive
source_url: https://bg3.wiki/wiki/Extra_Attack
source_revision: 432537
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- ExtraAttack
---

# Extra Attack

> See also the [Warlock](https://bg3.wiki/wiki/Warlock) version [Deepened Pact](https://bg3.wiki/wiki/Deepened_Pact)

**Extra Attack** is a passive feature that allows you to make an additional attack when making an Attack [Action](https://bg3.wiki/wiki/Action).

## Description

You can make an additional free attack after making an unarmed or weapon attack.

## Technical details

UID

`ExtraAttack`

Property flags: Highlighted

Stats functor context: `OnCast`, `OnStatusApplied`, `OnStatusRemoved`

## How to learn

Classes:

- Class level 5: [Barbarian](https://bg3.wiki/wiki/Barbarian), [Fighter](https://bg3.wiki/wiki/Fighter), [Monk](https://bg3.wiki/wiki/Monk), [Paladin](https://bg3.wiki/wiki/Paladin), and [Ranger](https://bg3.wiki/wiki/Ranger)
- Class level 6: [College of Swords](https://bg3.wiki/wiki/College_of_Swords), [College of Valour](https://bg3.wiki/wiki/College_of_Valour), and [Bladesinging](https://bg3.wiki/wiki/Bladesinging)

## Notes

- The initial attack needs to cost an [Action](https://bg3.wiki/wiki/Resources#Action) for Extra Attack to trigger;
  - Therefore [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action) (like [Off-hand Attack](https://bg3.wiki/wiki/Off-Hand_Attack_(Melee)), [Flurry of Blows](https://bg3.wiki/wiki/Flurry_of_Blows), [Great Weapon Master: Bonus Attack](https://bg3.wiki/wiki/Great_Weapon_Master:_Bonus_Attack_(attack)), [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight)'s [War Magic](https://bg3.wiki/wiki/War_Magic)) or [Reactions](https://bg3.wiki/wiki/Resources#Reaction) (like [Opportunity Attack](https://bg3.wiki/wiki/Opportunity_Attack) or [Riposte](https://bg3.wiki/wiki/Riposte)) do not qualify, but [Greater Kushigo Counter](https://bg3.wiki/wiki/Greater_Kushigo_Counter) can trigger extra attack if it is triggered on players turn via an opportunity attack.
  - Any attack that uses a weapon, unarmed, or throwing attack roll can trigger, and be affected by Extra Attack. There are also some other abilities that are explicitly coded to work:[1]
    - [Commander's Strike](https://bg3.wiki/wiki/Commander%27s_Strike)[1]
    - [Bufotoxin](https://bg3.wiki/wiki/Bufotoxin)[1]
    - [Smokepowder Arrow](https://bg3.wiki/wiki/Smokepowder_Arrow)[1]
    - [Arcane Shot: Seeking Arrow](https://bg3.wiki/wiki/Arcane_Shot:_Seeking_Arrow)[1]
    - [Arcane Shot: Piercing Arrow](https://bg3.wiki/wiki/Arcane_Shot:_Piercing_Arrow)[1]
  - Once Extra Attack is triggered all affected attacks will glow white and the action point will be removed from their cost. Other resources like bonus actions or class resources will stay.
- Additional instances of Extra Attack do *not* stack; a multiclassed [Ranger](https://bg3.wiki/wiki/Ranger) and [Fighter](https://bg3.wiki/wiki/Fighter) with 5+ Levels in each will still only have 1 Extra Attack.
  - [Deepened Pact](https://bg3.wiki/wiki/Deepened_Pact) ([Pact of the Blade](https://bg3.wiki/wiki/Pact_of_the_Blade_(passive_feature)))'s Extra Attack *does* stack, but not in [Honour mode](https://bg3.wiki/wiki/Honour_mode).
  - Level 11 Fighters gain [an improved version of this ability](https://bg3.wiki/wiki/Improved_Extra_Attack), allowing for 2 Extra Attacks per trigger.
- Some other [Classes](https://bg3.wiki/wiki/Classes) have their own version of Extra Attack;
  - Pact of the Blade Warlock's Deepened Pact at level 5 applies only to attacks made with the pact weapon.
  - Pact of the Chain Warlock's Deepened Pact at level 5 enables an extra attack for their familiar.
  - [Druid's](https://bg3.wiki/wiki/Druid) [Wild Strike](https://bg3.wiki/wiki/Wild_Strike) and [Improved Wild Strike](https://bg3.wiki/wiki/Improved_Wild_Strike) at Level 5 and 10.
  - [Beast Master](https://bg3.wiki/wiki/Beast_Master) Ranger's [Bestial Fury](https://bg3.wiki/wiki/Bestial_Fury) at level 11 enables an extra attack for their companion.
- An attack made with the action gained from [Action Surge](https://bg3.wiki/wiki/Action_Surge) can trigger Extra Attack, regardless of difficulty.
- Druids lose [Wild Strike's](https://bg3.wiki/wiki/Wild_Strike) extra attacks if transformed to humanoid form and then back to some animal form.

### Non-Honour mode

The notes below are changed to specifically *not* work in the [Honour mode](https://bg3.wiki/wiki/Honour_mode) difficulty. They still work in [Explorer](https://bg3.wiki/wiki/Explorer), [Balanced](https://bg3.wiki/wiki/Balanced) and [Tactician](https://bg3.wiki/wiki/Tactician):

- Warlock's Pact of the Blade Deepened Pact *does* stack with other sources.
- Sources of additional actions like [Hastened](https://bg3.wiki/wiki/Hastened_(condition)) and [Elixir of Bloodlust](https://bg3.wiki/wiki/Elixir_of_Bloodlust_(condition)) can *also* have Extra Attack apply. Only Action Surge works in honour mode.
  - For example, a Hastened Level 11 Fighter with Elixir of Bloodlust on [Tactician difficulty](https://bg3.wiki/wiki/Difficulty#Tactician) or below could attack 6 times, then an additional 3 times if they got a kill that round.

## Bugs

- If a character is in [turn-based mode](https://bg3.wiki/wiki/Turn-based_mode) and makes an attack that either starts a combat or makes the character [join the first round of an in-progress combat](https://bg3.wiki/wiki/Initiative#Joining_combat_late), then that attack does not trigger Extra Attack.

## Brief preview

Can make an additional attack after an unarmed or weapon attack.

## References

1. ↑ 1.0 1.1 1.2 1.3 1.4 1.5 This information can be found in the definition of `ExtraAttackSpellCheck()` in `Game/scripts/thoth/CommonConditions.khn` obtained from unpacking `Game.pak`. (See [Modding:Unpacking_and_converting_files](https://bg3.wiki/wiki/Modding:Unpacking_and_converting_files)).
