---
id: scroll-of-slow
title_en: Scroll of Slow
section: items/consumables
source_url: https://bg3.wiki/wiki/Scroll_of_Slow
source_revision: 422917
source_lastmod: '2026-11-24T21:02:23Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Scrolls
- Rare items
uids:
- LOOT_SCROLL_Slow
- 4c990ca3-01f6-4536-b8f3-c26cd9a0ca8b
- OBJ_Scroll_Slow
---

# Scroll of Slow

Scroll of Slow is a single-use scroll that allows the user to cast [Slow](../../spells/level-3/slow.md) as an action.

## Properties

- [Scrolls](scrolls.md)
- Single Use
- Rarity: Rare
- Weight: 0.02 kg (0.04 lb)
- Price: 100 gp
- UID `LOOT_SCROLL_Slow` UUID `4c990ca3-01f6-4536-b8f3-c26cd9a0ca8b` Stats `OBJ_Scroll_Slow`

### Effect

[Action](../../core-rules/resources.md)

- Inflicts [Slowed](../../conditions/slowed.md) up to 6 targets.*[See: Bugs]*
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## Condition: Slowed

**[Slowed](../../conditions/slowed.md)**

Duration: 10 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity's [Movement Speed](../../core-rules/resources.md) is halved, and its [Armour Class](../../core-rules/armour-class.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) are reduced by 2.
- The entity can't take [Reactions](../../core-rules/resources.md)*[[See Notes](../../conditions/slowed.md)]* or make more than 1 attack per turn,*[[See: Bugs](../../conditions/slowed.md)]* and can only take either an [Action](../../core-rules/resources.md) or a [Bonus Action](../../core-rules/resources.md).
- Spells cast might be delayed for 1 turn.*[[See: Bugs](../../conditions/slowed.md)]*

## Where to find

- Sold by traders, found in containers, and carried by enemies

## Bugs

- When cast via scroll using the keyboard and mouse UI, Slow *requires* 6 targets; as enemies cannot be selected twice and allies are not targetable, this scroll might be difficult to use.
