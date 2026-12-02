---
id: grasping-vine
title_en: Grasping Vine
section: spells/level-4
source_url: https://bg3.wiki/wiki/Grasping_Vine
source_revision: 433663
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Conjuration spells
- Bonus actions
- Bugs
- Summoning actions
uids:
- Target_GraspingVine
properties:
  Cost: Bonus Action + Level 4 Spell Slot
  Details:
  - 'Range: 9 m (30 ft)'
  - 'Creates Area: Twisting Vines'
---

# Grasping Vine

> For the creature, see [Grasping Vine (Creature)](https://bg3.wiki/wiki/Grasping_Vine_(Creature)).

**Grasping Vine** is a [level 4 conjuration spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to summon a [Grasping Vine](https://bg3.wiki/wiki/Grasping_Vine_(Creature)) which can pull enemies toward itself.

## Description

Summon a giant vine capable of dragging creatures toward itself.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**
  - Range: 9 m (30 ft)
  - Creates Area: Twisting Vines

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_GraspingVine`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Creature: Grasping Vine (creature)

| [STR](https://bg3.wiki/wiki/Strength) **16** (+3) | [DEX](https://bg3.wiki/wiki/Dexterity) **16** (+3) | [CON](https://bg3.wiki/wiki/Constitution) **10** | [INT](https://bg3.wiki/wiki/Intelligence) **2** (-4) | [WIS](https://bg3.wiki/wiki/Wisdom) **2** (-4) | [CHA](https://bg3.wiki/wiki/Charisma) **2** (-4) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | 10 turns | 10 turns | 10 turns |
| Hit Points | Hit Points | Hit Points | 20 | 20 | 20 |
| Armour Class | Armour Class | Armour Class | 13 | 13 | 13 |
| Movement Speed | Movement Speed | Movement Speed | 0 m (0 ft) | 0 m (0 ft) | 0 m (0 ft) |

- **[Grasping Pull](https://bg3.wiki/wiki/Grasping_Pull) (Action)**: Grasp a target and pull it 9 m / 30 ft towards you. (Recharge: Per turn.)

## Area: Twisting Vines

**[Twisting Vines](https://bg3.wiki/wiki/Twisting_Vines)**Duration: 10 turnsAoE: 3 m (10 ft) Radius Difficult terrain - movement speed is halved and creatures may become Entangled. Entangled creatures cannot move. Type: [Surface](https://bg3.wiki/wiki/Area#Surface) Condition: Entangled **[Entangled](https://bg3.wiki/wiki/Entangled)**Duration: 1 turn[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) • Cannot move.<br>• [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) against the creature have [Advantage](https://bg3.wiki/wiki/Advantage), while the creature's Attack Rolls and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) have [Disadvantage](https://bg3.wiki/wiki/Disadvantage). Condition: Difficult Terrain: Vines **[Difficult Terrain: Vines](https://bg3.wiki/wiki/Difficult_Terrain:_Vines)**Duration: Whilst on surface • [Movement speed](https://bg3.wiki/wiki/Movement_Speed) halved.

## How to learn

Classes:

- Class level 7: [Druid](https://bg3.wiki/wiki/Druid), [Nature Domain](https://bg3.wiki/wiki/Nature_Domain) (Domain Spell), and [Circle of the Land](https://bg3.wiki/wiki/Circle_of_the_Land) (Forest or Swamp)

## Notes

- Prior to Patch 8, this spell required an [Action](https://bg3.wiki/wiki/Resources#Action) instead of a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) when upcast.

## Bugs

- The Grasping Vine does not have any assigned movement resource, but is not prevented from movement. As such, movement-granting abilities (such as [Soul Branding](https://bg3.wiki/wiki/Soul_Branding)) cast on the Grasping Vine allow it to move during its turn.
