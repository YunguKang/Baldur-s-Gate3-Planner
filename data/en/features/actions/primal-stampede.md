---
id: primal-stampede
title_en: Primal Stampede
section: features/actions
source_url: https://bg3.wiki/wiki/Primal_Stampede
source_revision: 421986
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Melee unarmed attacks
- Actions
- Movement-expending actions
- Sources of Bludgeoning damage
- Rush actions
uids:
- Rush_Primal_Stampede
properties:
  Cost: Action + Movement Speed
  'Damage: 1~4 + modifiers': 1d4 + Strength modifier Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - STR Save (DC 10 + Strength modifier)
  - 'AoE: 9 m (30 ft) Line'
  - 'Targets: All non-allied creatures in the path'
---

# Primal Stampede

**Primal Stampede** is a [Wildheart](https://bg3.wiki/wiki/Wildheart) barbarian class action only available while using [Rage: Elk Heart](https://bg3.wiki/wiki/Rage:_Elk_Heart), allowing you charge in a line dealing damage to all enemies and knocking them prone.

## Description

Charge forward, attacking all enemies in the way and possibly knocking them [Prone](https://bg3.wiki/wiki/Prone).

Available only when [Raging](https://bg3.wiki/wiki/Rage_(condition)).

Does not provoke Opportunity Attacks.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed)
- **Damage: 1~4 + modifiers**: 1d4 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 10 + Strength modifier)
  - AoE: 9 m (30 ft) Line
  - Targets: All non-allied creatures in the path

## Technical details

UID

`Rush_Primal_Stampede`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 2 turns

[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 10 + Strength modifier)

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Classes:

- Class level 3: [Wildheart](https://bg3.wiki/wiki/Wildheart)

Granted by spells:

- [Rage: Elk Heart](https://bg3.wiki/wiki/Rage:_Elk_Heart)

## Notes

- Hits all enemies, friendly NPCs, and objects within a 2 m (7 ft) radius along the charge path.
- This action triggers [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) and can be used with Extra Attack.
- Primal Stampede is coded as a melee, unarmed attack. However, rather than using the typical `UnarmedDamage` variable, Primal Stampede does a fixed 1d4 + Strength modifier Bludgeoning damage. Because of this, various other effects may not behave as expected.
  - Items and features that add a bonus to melee unarmed attack rolls apply to Primal Stampede. Examples include the attack roll components of [Tavern Brawler](https://bg3.wiki/wiki/Tavern_Brawler) and the [Gloves of Crushing](https://bg3.wiki/wiki/Gloves_of_Crushing). Items and features that add a bonus to all attack rolls also apply to Primal Stampede. Examples include the attack roll components of [Legacy of the Masters](https://bg3.wiki/wiki/Legacy_of_the_Masters) and [Mutilated Carapace](https://bg3.wiki/wiki/Mutilated_Carapace).
  - Items and features that add a bonus to unarmed damage do not apply to Primal Stampede. Examples include, ironically, the [Rage: Elk Heart](https://bg3.wiki/wiki/Rage:_Elk_Heart) damage bonus as well as the damage components of Tavern Brawler and the Gloves of Crushing. Items and features that add a damage bonus to all (relevant) damage do apply to Primal Stampede. Examples include the [Shadow-Cloaked Ring](https://bg3.wiki/wiki/Shadow-Cloaked_Ring), [Overloaded With Synaptic Power](https://bg3.wiki/wiki/Overloaded_With_Synaptic_Power_(condition)) (from [Psionic Overload](https://bg3.wiki/wiki/Psionic_Overload)), and the damage component of Mutilated Carapace.
  - Whether other non-attack-roll, non-damage-bonus effects apply to Primal Stampede depends upon how they are coded. To apply to Primal Stampede, the effect either needs to be so general that it would apply to any type of attack or damage, or it needs to apply to melee unarmed attacks without checking for unarmed damage.
    - Examples include: the [Bleeding](https://bg3.wiki/wiki/Bleeding) effect from the [Helldusk Gloves](https://bg3.wiki/wiki/Helldusk_Gloves), because that effect applies whenever you deal damage; the [Soul Catching](https://bg3.wiki/wiki/Soul_Catching) effect (but not the damage bonus) from the [Gloves of Soul Catching](https://bg3.wiki/wiki/Gloves_of_Soul_Catching), because that effect applies whenever you deal damage with an unarmed attack; and accumulating [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges) from [The Sparkle Hands](https://bg3.wiki/wiki/The_Sparkle_Hands), because that effect applies to all unarmed attacks that hit.
