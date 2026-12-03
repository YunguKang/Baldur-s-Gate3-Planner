---
id: animate-dead-zombie
title_en: 'Animate Dead: Zombie'
section: spells/level-3
source_url: https://bg3.wiki/wiki/Animate_Dead:_Zombie
source_revision: 320225
source_lastmod: '2026-11-28T13:24:51Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 3 Spells
- Necromancy spells
- Actions
- Summoning actions
uids:
- Target_AnimateDead_Zombie
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'Range: 3 m (10 ft)'
  - 'Targets: Medium or Small corpse'
---

# Animate Dead: Zombie

**Animate Dead: Zombie** is a [level 3 necromancy spell](../spells.md). This spell allows spellcasters to animate a corpse to create a [Zombie](../../creatures/zombie-animate-dead.md) that specializes in melee combat. They must target a corpse, and the zombie lasts until killed or the next long rest.

## Description

Create a zombie that specialises in melee combat.

The target must be a Medium or Small corpse.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Details**
  - Range: 3 m (10 ft)
  - Targets: Medium or Small corpse

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_AnimateDead_Zombie`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IgnorePreviouslyPickedEntities](../technical/ignorepreviouslypickedentities-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Creature: Zombie (Animate Dead)

| [STR](../../core-rules/abilities/strength.md) **16** (+3) | [DEX](../../core-rules/abilities/dexterity.md) **6** (-2) | [CON](../../core-rules/abilities/constitution.md) **16** (+3) | [INT](../../core-rules/abilities/intelligence.md) **3** (-4) | [WIS](../../core-rules/abilities/wisdom.md) **6** (-2) | [CHA](../../core-rules/abilities/charisma.md) **5** (-3) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | Until [long rest](../../core-rules/resting.md) | Until [long rest](../../core-rules/resting.md) | Until [long rest](../../core-rules/resting.md) |
| Hit Points | Hit Points | Hit Points | 22 | 22 | 22 |
| Armour Class | Armour Class | Armour Class | 8 | 8 | 8 |

- **[Slam](../../features/actions/slam-animate-dead-zombie.md) (Action)**: Hit a target with your bare fists and infect it with the [Crawling Gnaw](https://bg3.wiki/wiki/Crawling_Gnaw_(Condition)).

## How to learn

This spell is a variation of:<br>[Animate Dead](animate-dead.md)

## Notes

- This zombie applies a condition called [Crawling Gnaw](../../conditions/crawling-gnaw.md). If an enemy is killed while having this condition, a [Newborn Zombie](../../conditions/newborn-zombie.md) is automatically spawned from their corpse.
