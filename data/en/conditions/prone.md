---
id: prone
title_en: Prone
section: conditions
source_url: https://bg3.wiki/wiki/Prone
source_revision: 445005
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Suppressed condition sources
- Legacy condition section
- No stack ID
- Has status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Conditions
uids:
- PRONE
---

# Prone

> "Prone" redirects here. For the status group, see [Prone (status group)](https://bg3.wiki/wiki/Prone_(status_group)).

**Prone**

- Can't move or take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](../core-rules/abilities/strength.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

[Prone](https://bg3.wiki/wiki/Prone_(status_group)), [Unconscious](https://bg3.wiki/wiki/Unconscious_(status_group))

## Technical details

UID

`PRONE`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Prone](https://bg3.wiki/wiki/SG_Prone), [SG_Condition](https://bg3.wiki/wiki/SG_Condition), [SG_Unconscious](https://bg3.wiki/wiki/SG_Unconscious)

[Loses duration](../core-rules/conditions.md): start of turn

[More properties](https://bg3.wiki/wiki/Status_properties): [DisableOverhead](https://bg3.wiki/wiki/Status_properties/DisableOverhead), [IgnoredByImmobilized](https://bg3.wiki/wiki/Status_properties/IgnoredByImmobilized), [InitiateCombat](https://bg3.wiki/wiki/Status_properties/InitiateCombat)

## Sources of Prone

### Indefinite duration

The following sources of Prone inflict the condition indefinitely. It can still be removed if the affected creature spends movement speed to get up. However, if the creature is unable to move (for example, due to [Ensnared](https://bg3.wiki/wiki/Ensnared), [Enwebbed](enwebbed.md), [Frightened](frightened.md), [Heavily Encumbered](heavily-encumbered.md), [Maimed](https://bg3.wiki/wiki/Maimed), or [Restrained](https://bg3.wiki/wiki/Restrained)), it remains Prone indefinitely.

- [Water Whip: Knock Prone](https://bg3.wiki/wiki/Water_Whip:_Knock_Prone)
- [Trip Attack (Ranged)](https://bg3.wiki/wiki/Trip_Attack_(Ranged))

### Two turn duration

Two turns is the typical duration for a Prone effect. Since the duration of Prone ticks down at the start of the affected creature's turn, a 2-turn duration is effectively 1 round. The exact behaviour is as follows:

- At the start of the affected creature's turn, the remaining duration ticks down to 1 turn.
- If the affected creature can spend movement speed, it does so and stands up, and the remaining turn of Prone is removed.
  - If it cannot, it remains Prone and skips its turn. In this case, at the start of the following turn, the creature expends half of its movement speed (if able) and stands up, and Prone is removed.
- If Prone is caused by certain sources, such as [Brutal Leap](https://bg3.wiki/wiki/Brutal_Leap), [Primal Stampede](https://bg3.wiki/wiki/Primal_Stampede), [Reverberation](https://bg3.wiki/wiki/Reverberation), or [Throw](../features/actions/throw.md), duration 1 cannot be increased to 2 before the condition ends, which usually means not until the next turn. For some other sources, such as [Ice](https://bg3.wiki/wiki/Ice), a separate Prone condition with duration 2 can be applied.

The following sources have a duration of 2 turns:

- [Adhesive Whip](https://bg3.wiki/wiki/Adhesive_Whip)
- [Backbreaker](https://bg3.wiki/wiki/Backbreaker)
- [Bite (Sabre-Toothed Tiger)](https://bg3.wiki/wiki/Bite_(Sabre-Toothed_Tiger))
- [Boar Charge](https://bg3.wiki/wiki/Boar_Charge)
- [Brutal Leap](https://bg3.wiki/wiki/Brutal_Leap)
- [Charge (Deep Rothé)](https://bg3.wiki/wiki/Charge_(Deep_Roth%C3%A9))
- [Charge (Minotaur)](https://bg3.wiki/wiki/Charge_(Minotaur))
- [Crushing Flight](https://bg3.wiki/wiki/Crushing_Flight)
- [Deadly Leap](https://bg3.wiki/wiki/Deadly_Leap)
- [Diving Strike](https://bg3.wiki/wiki/Diving_Strike)
- [Grounded Thunder Strike](https://bg3.wiki/wiki/Grounded_Thunder_Strike)
- [Impulse Blast](https://bg3.wiki/wiki/Impulse_Blast)
- [Ironbound Pursuit](https://bg3.wiki/wiki/Ironbound_Pursuit)
- [Lunging Bite](https://bg3.wiki/wiki/Lunging_Bite)
- [Multiattack (Owlbear)](https://bg3.wiki/wiki/Multiattack_(Owlbear))
- [Pounce (Alioramus)](https://bg3.wiki/wiki/Pounce_(Alioramus))
- [Pounce (Dilophosaurus)](https://bg3.wiki/wiki/Pounce_(Dilophosaurus))
- [Pounce (Hook Horror)](https://bg3.wiki/wiki/Pounce_(Hook_Horror))
- [Pounce (Panther)](https://bg3.wiki/wiki/Pounce_(Panther))
- [Primal Stampede](https://bg3.wiki/wiki/Primal_Stampede)
- [Quake](https://bg3.wiki/wiki/Quake)
- [Relentless Lunge](https://bg3.wiki/wiki/Relentless_Lunge)
- [Reverberation](https://bg3.wiki/wiki/Reverberation)
- [Rolan's Thunderwave](https://bg3.wiki/wiki/Rolan's_Thunderwave)
- [Rush (Boar)](https://bg3.wiki/wiki/Rush_(Boar))
- [Scar of the Sirocco](https://bg3.wiki/wiki/Scar_of_the_Sirocco)
- [Slam (Ansur)](https://bg3.wiki/wiki/Slam_(Ansur))
- [Slam (Grym)](https://bg3.wiki/wiki/Slam_(Grym))
- [Slam (Ogre)](https://bg3.wiki/wiki/Slam_(Ogre))
- [Soil-Clogged Slam](https://bg3.wiki/wiki/Soil-Clogged_Slam)
- [Stormheart Nova](https://bg3.wiki/wiki/Stormheart_Nova)
- [Strengthened Force Tunnel](https://bg3.wiki/wiki/Strengthened_Force_Tunnel)
- [Topple the Big Folk](https://bg3.wiki/wiki/Topple_the_Big_Folk)
- [Trephination](https://bg3.wiki/wiki/Trephination)
- [Trumpet of Blasting](https://bg3.wiki/wiki/Trumpet_of_Blasting)
- [Volatile Cluster](https://bg3.wiki/wiki/Volatile_Cluster)

### One turn duration

The following sources inflict Prone only for 1 turn. Since the duration of Prone ticks down at the start of an affected creature's turn, the condition ends *even if* the creature somehow lacks the movement speed required to stand up. Since creatures typically regain their movement speed at the start of their turn, this is only relevant if the creature is also afflicted with a movement-restricting condition.

- [Absolute Consumption](https://bg3.wiki/wiki/Absolute_Consumption_(stage_5))
- [Break of Dawn](https://bg3.wiki/wiki/Break_of_Dawn)
- [Bulwark Rebuke](https://bg3.wiki/wiki/Bulwark_Rebuke)
- [Burrow (Badger)](https://bg3.wiki/wiki/Burrow_(Badger))
- [Crushing Flight (Owlbear Wild Shape)](https://bg3.wiki/wiki/Crushing_Flight_(Owlbear_Wild_Shape))
- [Destructive Wave](https://bg3.wiki/wiki/Destructive_Wave)
- [Destructive Wave: Necrotic](https://bg3.wiki/wiki/Destructive_Wave:_Necrotic)
- [Destructive Wave: Radiant](https://bg3.wiki/wiki/Destructive_Wave:_Radiant)
- [Enraged Throw](https://bg3.wiki/wiki/Enraged_Throw)
- [Fire Wave](https://bg3.wiki/wiki/Fire_Wave)
- [Fist of Unbroken Air](https://bg3.wiki/wiki/Fist_of_Unbroken_Air)
- [Flurry of Blows: Topple](https://bg3.wiki/wiki/Flurry_of_Blows:_Topple)
- [Forceful Throw](https://bg3.wiki/wiki/Forceful_Throw)
- [Gale (class action)](https://bg3.wiki/wiki/Gale_(class_action))
- [Grease](https://bg3.wiki/wiki/Grease_(surface))
- [Greasy Discharge](https://bg3.wiki/wiki/Greasy_Discharge)
- [Honeyed Paws](https://bg3.wiki/wiki/Honeyed_Paws)
- [Ice](https://bg3.wiki/wiki/Ice)
- [Improvised Melee Weapon](https://bg3.wiki/wiki/Improvised_Melee_Weapon)
- [Improvised Melee Weapon (Bonus Action)](https://bg3.wiki/wiki/Improvised_Melee_Weapon_(Bonus_Action))
- [Legion of Bees: Mighty Knockback](https://bg3.wiki/wiki/Legion_of_Bees:_Mighty_Knockback)
- [Main Hand Attack (Steel Watcher)](https://bg3.wiki/wiki/Main_Hand_Attack_(Steel_Watcher))
- [Merciless Crush](https://bg3.wiki/wiki/Merciless_Crush)
- [Multiattack (Flesh)](https://bg3.wiki/wiki/Multiattack_(Flesh))
- [Multiattack (Steel Watcher Titan)](https://bg3.wiki/wiki/Multiattack_(Steel_Watcher_Titan))
- [Off Balance](https://bg3.wiki/wiki/Off_Balance_(Gargantuan_Cleave))
- [Repelling Protocol](https://bg3.wiki/wiki/Repelling_Protocol)
- [Reprimand](https://bg3.wiki/wiki/Reprimand)
- [Sewage](https://bg3.wiki/wiki/Sewage)
- [Shadowjaw Bite](https://bg3.wiki/wiki/Shadowjaw_Bite)
- [Shield Blow](https://bg3.wiki/wiki/Shield_Blow)
- [Slam (Brewer Zombie, tactician)](https://bg3.wiki/wiki/Slam_(Brewer_Zombie,_tactician))
- [Telekinetic Thrust](https://bg3.wiki/wiki/Telekinetic_Thrust)
- [Throat Punch](https://bg3.wiki/wiki/Throat_Punch)
- [Throw](../features/actions/throw.md)
- [Thunderous Smite](https://bg3.wiki/wiki/Thunderous_Smite)
- [Topple](https://bg3.wiki/wiki/Topple)
- [Trip Attack (Melee)](https://bg3.wiki/wiki/Trip_Attack_(Melee))

## Notes

- A character with the [Athlete](../feats/feats.md) feat spends only 1.5 m (5 ft) of [Movement Speed](../core-rules/resources.md) to stand up.
- If a character falls Prone, ending their turn, another character acting on the same turn in [initiative](../core-rules/initiative.md) can use the [Help](../features/actions/help.md) action to remove the Prone condition, effectively "un-skipping" that character's turn and allowing them to act normally. Concentration is still broken, however.
- Creatures use 50% of their *available* movement speed to stand up. So, knocking a creature Prone and reducing its movement speed below 50% does not prevent it from standing up and automatically skip its next turn.
