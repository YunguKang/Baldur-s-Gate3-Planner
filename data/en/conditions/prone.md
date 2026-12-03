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

> "Prone" redirects here. For the status group, see [Prone (status group)](technical/prone-status-group.md).

**Prone**

- Can't move or take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md), and has [Disadvantage](../core-rules/advantage.md) on [Strength](../core-rules/abilities/strength.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

[Prone](technical/prone-status-group.md), [Unconscious](technical/unconscious-status-group.md)

## Technical details

UID

`PRONE`

[Status groups](../core-rules/status-groups.md): [SG_Prone](technical/prone-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Unconscious](technical/unconscious-status-group.md)

[Loses duration](../core-rules/conditions.md): start of turn

[More properties](../core-rules/conditions.md): [DisableOverhead](technical/status-properties-disableoverhead.md), [IgnoredByImmobilized](technical/status-properties-ignoredbyimmobilized.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## Sources of Prone

### Indefinite duration

The following sources of Prone inflict the condition indefinitely. It can still be removed if the affected creature spends movement speed to get up. However, if the creature is unable to move (for example, due to [Ensnared](ensnared.md), [Enwebbed](enwebbed.md), [Frightened](frightened.md), [Heavily Encumbered](heavily-encumbered.md), [Maimed](maimed.md), or [Restrained](restrained.md)), it remains Prone indefinitely.

- [Water Whip: Knock Prone](../features/actions/water-whip-knock-prone.md)
- [Trip Attack (Ranged)](../features/actions/trip-attack-ranged.md)

### Two turn duration

Two turns is the typical duration for a Prone effect. Since the duration of Prone ticks down at the start of the affected creature's turn, a 2-turn duration is effectively 1 round. The exact behaviour is as follows:

- At the start of the affected creature's turn, the remaining duration ticks down to 1 turn.
- If the affected creature can spend movement speed, it does so and stands up, and the remaining turn of Prone is removed.
  - If it cannot, it remains Prone and skips its turn. In this case, at the start of the following turn, the creature expends half of its movement speed (if able) and stands up, and Prone is removed.
- If Prone is caused by certain sources, such as [Brutal Leap](../features/actions/brutal-leap.md), [Primal Stampede](../features/actions/primal-stampede.md), [Reverberation](reverberation.md), or [Throw](../features/actions/throw.md), duration 1 cannot be increased to 2 before the condition ends, which usually means not until the next turn. For some other sources, such as [Ice](../core-rules/surfaces/ice.md), a separate Prone condition with duration 2 can be applied.

The following sources have a duration of 2 turns:

- [Adhesive Whip](../features/actions/adhesive-whip.md)
- [Backbreaker](../features/actions/backbreaker.md)
- [Bite (Sabre-Toothed Tiger)](../features/actions/bite-sabre-toothed-tiger.md)
- [Boar Charge](../features/actions/boar-charge.md)
- [Brutal Leap](../features/actions/brutal-leap.md)
- [Charge (Deep Rothé)](../features/actions/charge-deep-rothe.md)
- [Charge (Minotaur)](../features/actions/charge-minotaur.md)
- [Crushing Flight](../features/actions/crushing-flight.md)
- [Deadly Leap](../features/actions/deadly-leap.md)
- [Diving Strike](../features/actions/diving-strike.md)
- [Grounded Thunder Strike](../features/actions/grounded-thunder-strike.md)
- [Impulse Blast](../features/passive/impulse-blast.md)
- [Ironbound Pursuit](../features/actions/ironbound-pursuit.md)
- [Lunging Bite](../features/actions/lunging-bite.md)
- [Multiattack (Owlbear)](../features/actions/multiattack-owlbear.md)
- [Pounce (Alioramus)](../features/actions/pounce-alioramus.md)
- [Pounce (Dilophosaurus)](../features/actions/pounce-dilophosaurus.md)
- [Pounce (Hook Horror)](../features/actions/pounce-hook-horror.md)
- [Pounce (Panther)](../features/actions/pounce-panther.md)
- [Primal Stampede](../features/actions/primal-stampede.md)
- [Quake](../features/actions/quake.md)
- [Relentless Lunge](../features/actions/relentless-lunge.md)
- [Reverberation](reverberation.md)
- [Rolan's Thunderwave](../spells/level-1/rolans-thunderwave.md)
- [Rush (Boar)](../features/actions/rush-boar.md)
- [Scar of the Sirocco](../features/passive/scar-of-the-sirocco.md)
- [Slam (Ansur)](../features/actions/slam-ansur.md)
- [Slam (Grym)](../features/actions/slam-grym.md)
- [Slam (Ogre)](../features/actions/slam-ogre.md)
- [Soil-Clogged Slam](../features/actions/soil-clogged-slam.md)
- [Stormheart Nova](../features/actions/stormheart-nova.md)
- [Strengthened Force Tunnel](../features/illithid-powers/strengthened-force-tunnel.md)
- [Topple the Big Folk](../features/actions/topple-the-big-folk.md)
- [Trephination](../features/actions/trephination.md)
- [Trumpet of Blasting](../features/actions/trumpet-of-blasting.md)
- [Volatile Cluster](../features/actions/volatile-cluster.md)

### One turn duration

The following sources inflict Prone only for 1 turn. Since the duration of Prone ticks down at the start of an affected creature's turn, the condition ends *even if* the creature somehow lacks the movement speed required to stand up. Since creatures typically regain their movement speed at the start of their turn, this is only relevant if the creature is also afflicted with a movement-restricting condition.

- [Absolute Consumption](absolute-consumption-stage-5.md)
- [Break of Dawn](../features/actions/break-of-dawn.md)
- [Bulwark Rebuke](../features/actions/bulwark-rebuke.md)
- [Burrow (Badger)](../features/actions/burrow-badger.md)
- [Crushing Flight (Owlbear Wild Shape)](../features/actions/crushing-flight-owlbear-wild-shape.md)
- [Destructive Wave](../spells/level-5/destructive-wave.md)
- [Destructive Wave: Necrotic](../spells/level-5/destructive-wave-necrotic.md)
- [Destructive Wave: Radiant](../spells/level-5/destructive-wave-radiant.md)
- [Enraged Throw](../features/actions/enraged-throw.md)
- [Fire Wave](../features/actions/fire-wave.md)
- [Fist of Unbroken Air](../features/actions/fist-of-unbroken-air.md)
- [Flurry of Blows: Topple](../features/actions/flurry-of-blows-topple.md)
- [Forceful Throw](../features/actions/forceful-throw.md)
- [Gale (class action)](../features/actions/gale-class-action.md)
- [Grease](../core-rules/surfaces/grease-surface.md)
- [Greasy Discharge](../features/actions/greasy-discharge.md)
- [Honeyed Paws](../features/actions/honeyed-paws.md)
- [Ice](../core-rules/surfaces/ice.md)
- [Improvised Melee Weapon](../features/actions/improvised-melee-weapon.md)
- [Improvised Melee Weapon (Bonus Action)](../features/actions/improvised-melee-weapon-bonus-action.md)
- [Legion of Bees: Mighty Knockback](../features/actions/legion-of-bees-mighty-knockback.md)
- [Main Hand Attack (Steel Watcher)](../features/actions/main-hand-attack-steel-watcher.md)
- [Merciless Crush](../features/actions/merciless-crush.md)
- [Multiattack (Flesh)](../features/actions/multiattack-flesh.md)
- [Multiattack (Steel Watcher Titan)](../features/actions/multiattack-steel-watcher-titan.md)
- [Off Balance](off-balance-gargantuan-cleave.md)
- [Repelling Protocol](../features/actions/repelling-protocol.md)
- [Reprimand](../features/actions/reprimand.md)
- [Sewage](../core-rules/surfaces/sewage.md)
- [Shadowjaw Bite](../features/actions/shadowjaw-bite.md)
- [Shield Blow](../features/actions/shield-blow.md)
- [Slam (Brewer Zombie, tactician)](../features/actions/slam-brewer-zombie-tactician.md)
- [Telekinetic Thrust](../features/actions/telekinetic-thrust.md)
- [Throat Punch](../features/actions/throat-punch.md)
- [Throw](../features/actions/throw.md)
- [Thunderous Smite](../spells/level-1/thunderous-smite.md)
- [Topple](../features/actions/topple.md)
- [Trip Attack (Melee)](../features/actions/trip-attack-melee.md)

## Notes

- A character with the [Athlete](../feats/feats.md) feat spends only 1.5 m (5 ft) of [Movement Speed](../core-rules/resources.md) to stand up.
- If a character falls Prone, ending their turn, another character acting on the same turn in [initiative](../core-rules/initiative.md) can use the [Help](../features/actions/help.md) action to remove the Prone condition, effectively "un-skipping" that character's turn and allowing them to act normally. Concentration is still broken, however.
- Creatures use 50% of their *available* movement speed to stand up. So, knocking a creature Prone and reducing its movement speed below 50% does not prevent it from standing up and automatically skip its next turn.
