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

**Grasping Vine** is a [level 4 conjuration spell](../spells.md). It allows spellcasters to summon a [Grasping Vine](https://bg3.wiki/wiki/Grasping_Vine_(Creature)) which can pull enemies toward itself.

## Description

Summon a giant vine capable of dragging creatures toward itself.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Level 4 Spell Slot](../spells.md)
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

| [STR](../../core-rules/abilities/strength.md) **16** (+3) | [DEX](../../core-rules/abilities/dexterity.md) **16** (+3) | [CON](../../core-rules/abilities/constitution.md) **10** | [INT](../../core-rules/abilities/intelligence.md) **2** (-4) | [WIS](../../core-rules/abilities/wisdom.md) **2** (-4) | [CHA](../../core-rules/abilities/charisma.md) **2** (-4) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | 10 turns | 10 turns | 10 turns |
| Hit Points | Hit Points | Hit Points | 20 | 20 | 20 |
| Armour Class | Armour Class | Armour Class | 13 | 13 | 13 |
| Movement Speed | Movement Speed | Movement Speed | 0 m (0 ft) | 0 m (0 ft) | 0 m (0 ft) |

- **[Grasping Pull](https://bg3.wiki/wiki/Grasping_Pull) (Action)**: Grasp a target and pull it 9 m / 30 ft towards you. (Recharge: Per turn.)

## Area: Twisting Vines

**[Twisting Vines](https://bg3.wiki/wiki/Twisting_Vines)**Duration: 10 turnsAoE: 3 m (10 ft) Radius Difficult terrain - movement speed is halved and creatures may become Entangled. Entangled creatures cannot move. Type: [Surface](../../core-rules/areas.md) Condition: Entangled **[Entangled](../../conditions/entangled.md)**Duration: 1 turn[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Cannot move.<br>• [Attack Rolls](../../core-rules/attacks.md) against the creature have [Advantage](../../core-rules/advantage.md), while the creature's Attack Rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md). Condition: Difficult Terrain: Vines **[Difficult Terrain: Vines](../../conditions/difficult-terrain-vines.md)**Duration: Whilst on surface • [Movement speed](../../core-rules/resources.md) halved.

## How to learn

Classes:

- Class level 7: [Druid](../../classes/druid.md), [Nature Domain](../../classes/subclasses/nature-domain.md) (Domain Spell), and [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Forest or Swamp)

## Notes

- Prior to Patch 8, this spell required an [Action](../../core-rules/resources.md) instead of a [Bonus Action](../../core-rules/resources.md) when upcast.

## Bugs

- The Grasping Vine does not have any assigned movement resource, but is not prevented from movement. As such, movement-granting abilities (such as [Soul Branding](https://bg3.wiki/wiki/Soul_Branding)) cast on the Grasping Vine allow it to move during its turn.
