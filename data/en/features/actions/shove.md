---
id: shove
title_en: Shove
section: features/actions
source_url: https://bg3.wiki/wiki/Shove
source_revision: 441197
source_lastmod: '2026-11-28T13:23:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Actions that push or pull
- Common actions
uids:
- Target_Shove
properties:
  Cost: Bonus Action
  Details:
  - 'Range: 1.5 m (5 ft)'
  - 'Pushes: Shove distance'
---

# Shove

**Shove** is a common [bonus action](https://bg3.wiki/wiki/Bonus_action) which allows the user to shove an creature or object, pushing it away (and possibly off ledges or into harmful effects).

## Description

Try to push your target away. Your chances depend on your [Athletics](../../core-rules/skills/athletics.md), and are higher if you're hidden or invisible.

The shove distance depends on your [Strength](../../core-rules/abilities/strength.md) and the target's weight.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: 1.5 m (5 ft)
  - Pushes: Shove distance

## Technical details

UID

`Target_Shove`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), CombatLogSetSingleLineRoll, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Overview

Shove is a basic, common action available to almost every humanoid. Because of [falling damage](../../core-rules/falling-damage.md) and chasms, shoving can be an extremely potent action both when used by or against the party. Shove has a dedicated keybind (V) with the keyboard and mouse interface. It can also be used from the ability bar like any other ability.

Using Shove shows a percentage chance preview and the trajectory and landing position of the object or character if the push is successful. The odds of success with, and the distance of, the shove depend on a number of factors described below:

For a shove to be valid, the target creature must land in a position where it could normally stand, or in a dedicated chasm. Chasms can be identified by the "Chasm" tooltip which appears when hovering the cursor over them. Pushing a creature into a chasm instantly kills it, but the body and any loot it carries is (usually) lost forever.

Attempting to push a creature into an invalid location (for example, into a wall) shows a red shove preview. While the game does not prevent the player character from making an invalid shove, doing so does not move the target - even if the roll is successful.

## Roll

When attempting to shove a non-allied creature, both the target and the shover make skill checks in a *contested* roll. The shover makes a normal [Athletics](../../core-rules/skills/athletics.md) check against a DC determined by the target's passive skill using either Athletics *or* [Acrobatics](../../core-rules/skills/acrobatics.md), whichever is higher.[1]*[See: Bugs]* This passive skill is equal to 10 + skill bonus with [Advantage](../../core-rules/advantage.md) on the relevant skill checks adding 5 and [Disadvantage](https://bg3.wiki/wiki/Disadvantage) subtracting 5. For example, a barbarian at level 1, with 17 Strength, proficiency in Athletics, and currently [Raging](https://bg3.wiki/wiki/Rage_(condition)) has a passive Athletics skill of:

10 + 3 (STR modifier) + 2 (Proficiency) + 5 (Advantage on STR checks) = 20

If the shover's roll meets or exceeds the target's passive skill, the shove is successful. Shove attempts cannot critically fail. Both [Hiding](https://bg3.wiki/wiki/Hiding) and [Invisibility](https://bg3.wiki/wiki/Invisible) grant [Advantage](../../core-rules/advantage.md) on shove's Athletics check.*[See: Bugs]*

Information on the contested skill check is not readily visible in-game since, in the combat log, the DC of a shove skill check is always erroneously shown as 0. The percentage chance preview before making a shove is accurate, however.

Shoving is one of the few cases where skill checks are made in combat. As a result, this is one of the few uses for the component of [Hex](https://bg3.wiki/wiki/Hex) which imposes [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on skill checks of a specified ability. Hexing [Strength](../../core-rules/abilities/strength.md) greatly reduces the chance of an enemy successfully shoving you and makes it easier to shove high Strength enemies. Hexing [Dexterity](../../core-rules/abilities/dexterity.md) makes it significantly easier to shove high Dexterity enemies. Note that it is not possible to see an enemy's skill bonuses in the inspect window. Therefore, in absence of such information, it may be advisable to hex the higher of these two [abilities](../../core-rules/abilities.md).

When targeting an ally, Shove does not require a skill check and always succeeds, provided all other prerequisites for a successful shove are met. This behaviour was added in Patch 6; prior to this, shoving allies required passing a skill check.

## Max weight

The weight of a target object and a creature's Strength score determine whether a shove attempt can be made in the first place. The requirement is:

Strength score×Multiplier≥Target object weight.

Note that this is the full Strength score, *not* the Strength ability modifier that is usually used. The multiplier is 12 unmodified, but is increased to 28.2 for [Enlarged](https://bg3.wiki/wiki/Enlarged) creatures, and decreased to 5.1 for [Reduced](https://bg3.wiki/wiki/Reduced) creatures.[2]

Smaller characters like [gnomes](../../races/gnome.md) *do not* receive penalties to their maximum shove weights. The multiplier is adjusted specifically by the Enlarged/Reduced conditions and has nothing to do with [creature size](../../core-rules/creature-size.md). Even functionally identical effects like [Elixir of The Colossus](https://bg3.wiki/wiki/Elixir_of_The_Colossus_(condition)) or [Giant Form](https://bg3.wiki/wiki/Giant_Form_(condition)) do not affect the maximum shove weight.

If the weight condition is not met, attempting to shove an object or creature displays a message "Too heavy to Shove."

## Distance

The distance an object or creature is shoved depends on the Strength of the shover and weight of the shoved object. This distance is restricted to a minimum of 1 m (3 ft) and a maximum of 6 m (20 ft).[3] Note, however, that the maximum shove distance assumes level terrain. When shoving an object off a ledge, it can go further than 6 m (20 ft) since it continues its parabolic trajectory as it falls.

## Tactics

Shove is an excellent tool to exploit terrain and environmental hazards. When pushing enemies off ledges, they take damage according to the [falling damage](../../core-rules/falling-damage.md) rules if falling at least 4 m (13 ft). Additionally, if falling least 8 m (27 ft), they are knocked [Prone](../../conditions/prone.md) with no [saving throw](https://bg3.wiki/wiki/Saving_throw). Pushing enemies into chasms is even more potent, but results in the loss of any loot they may carry.

Aside from the obvious use of pushing enemies to their deaths, Shove has a wide range of creative uses.

- Shoving can be used to avoid [Opportunity Attacks](../passive/opportunity-attack.md) by pushing a threatening enemy out of range before retreating, and opponents of the party may use this tactic.
- It can be used to rouse a creature from [Sleeping](../../conditions/sleeping.md) or help them shake off the effects of certain spells like [Hypnotic Pattern](https://bg3.wiki/wiki/Hypnotic_Pattern).
- Shoving (or even just attempting a shove) counts as an attack for the purposes of maintaining [Rage](https://bg3.wiki/wiki/Rage_(condition)).
- Allies can be shoved out of range of dangerous effects. For example, a player character can shove an ally [Garrotted](https://bg3.wiki/wiki/Garrotted) by a [Meazel](https://bg3.wiki/wiki/Meazel_(creature)) to break the effect.

## Related features

- [Boot of the Giants](https://bg3.wiki/wiki/Boot_of_the_Giants) - A special shove-like action that additionally deals [Unarmed Strike](unarmed-strike.md) damage to the target.
- [Charger](https://bg3.wiki/wiki/Charger) - Grants a special shove ability, [Charger: Shove](https://bg3.wiki/wiki/Charger:_Shove). While this ability costs a full [Action](../../core-rules/resources.md) *and* a [Bonus Action](../../core-rules/resources.md), it is not actually any stronger or more effective at shoving than the basic shove.
- [Displace](https://bg3.wiki/wiki/Displace) - When inflicting [falling damage](../../core-rules/falling-damage.md) through a shove, this feature adds bonus [Psychic](https://bg3.wiki/wiki/Psychic) damage.
- [Throw](throw.md) and [Improvised Melee Weapon](https://bg3.wiki/wiki/Improvised_Melee_Weapon) - Attempting to throw or use a creature as an improvised weapon involves a contested athletics roll, identical to shove except without advantage for hiding.

## Related items

- [Bracing Band](https://bg3.wiki/wiki/Bracing_Band) - Gain +1 AC for a turn after shoving an enemy. Also works when pushing an enemy any other way.
- [Corpsegrinder](https://bg3.wiki/wiki/Corpsegrinder) - The special weapon action uses normal shoving distance to determine the pushback.
- [Reaper's Embrace](https://bg3.wiki/wiki/Reaper's_Embrace), [The Mighty Cloth](https://bg3.wiki/wiki/The_Mighty_Cloth), [Boots of Striding](https://bg3.wiki/wiki/Boots_of_Striding), and [Helldusk Boots](https://bg3.wiki/wiki/Helldusk_Boots) can prevent you from being forcibly moved by Shove.

## Achievements

- **Shove Off**: Kill a creature with falling damage.

## Bugs

- If the target of a Shove has a condition which grants them Advantage on any kind of roll, they cannot use Acrobatics to set the DC for being shoved and use Athletics instead. In this case, the shover no longer gets advantage when hidden, and instead only receives advantage if the target of their Shove is hidden.

## References

1. ↑ From the definition of `ShoveCheck()` in `Scripts/thoth/helpers/CommonConditions.khn`.
2. ↑ From the definition of `CanShoveWeight()` in `Scripts/thoth/helpers/CommonConditions.khn`.
3. ↑ From the definitions of `ShoveDistanceMin` and `ShoveDistanceMax` in `Public/Shared/Stats/Generated/Data/Data.txt`.
