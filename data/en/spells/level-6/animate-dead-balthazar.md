---
id: animate-dead-balthazar
title_en: Animate Dead (Balthazar)
section: spells/level-6
source_url: https://bg3.wiki/wiki/Animate_Dead_(Balthazar)
source_revision: 415968
source_lastmod: '2026-11-28T13:28:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Necromancy spells
- Actions
- Summoning actions
uids:
- Target_SHA_Necromancer_ReclaimControl
properties:
  Cost: Action + Level 6 Spell Slot
  Details: 'Range: 22 m (73 ft)'
---

# Animate Dead (Balthazar)

> This article is about a special variant of the spell unique to Balthazar. For other uses, see [Animate Dead (disambiguation)](../../disambiguation/animate-dead-disambiguation.md).

**Animate Dead** is a [level 6 necromancy spell](../spells.md). This a unique variant of [Animate Dead](../level-3/animate-dead.md) that is cast by [Balthazar](../../creatures/balthazar.md) when fought in [Nightsong's Prison](https://bg3.wiki/wiki/Nightsong's_Prison). When cast, this spell reanimates the many surrounding piles of bones into an army of skeletons. It cannot be learned by party members.

## Description

Awaken the dead from their century-long slumber.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 6 Spell Slot](../spells.md)
- **Details**: Range: 22 m (73 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_SHA_Necromancer_ReclaimControl`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Creature: Zombie

| [STR](../../core-rules/abilities/strength.md) **16** (+3) | [DEX](../../core-rules/abilities/dexterity.md) **6** (-2) | [CON](../../core-rules/abilities/constitution.md) **16** (+3) | [INT](../../core-rules/abilities/intelligence.md) **3** (-4) | [WIS](../../core-rules/abilities/wisdom.md) **6** (-2) | [CHA](../../core-rules/abilities/charisma.md) **5** (-3) |
|---|---|---|---|---|---|
| Hit Points | Hit Points | Hit Points | 22 | 22 | 22 |
| Armour Class | Armour Class | Armour Class | 8 | 8 | 8 |

- **[Slam](../../features/actions/slam-zombie.md) (Action)**: Hit a target with your bare fists.

## How to learn

Used by creatures: [Balthazar](../../creatures/balthazar.md)

## Notes

- Balthazar will always cast this spell at the first available opportunity. Each pile of bones will reanimate into one of the following: [Apostate Defender](../../creatures/apostate-defender.md), [Apostate Sentinel](../../creatures/apostate-sentinel.md), [Apostate Destroyer](../../creatures/apostate-destroyer.md), [Apostate Librarian](../../creatures/apostate-librarian.md). The outcome for each pile of bones is fixed and predetermined.
- If a pile of bones is moved, the spawn point for the linked creature is moved to the same location. This can be abused by stacking multiple piles of bones on top of each other to make spawn points overlap, allowing multiple opponents to be damaged or killed quickly with area effect spells or pushing abilities like [Thunderwave](../level-1/thunderwave.md).
