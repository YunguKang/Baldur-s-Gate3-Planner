---
id: ring-of-spiteful-thunder
title_en: Ring of Spiteful Thunder
section: equipment/rings
source_url: https://bg3.wiki/wiki/Ring_of_Spiteful_Thunder
source_revision: 437998
source_lastmod: '2026-11-16T17:06:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Rings
- Uncommon items
- Interact Reverberation set
uids:
- MAG_Thunder_InflictDazeOnThunderDamage_Ring
- 5c05ff73-9d0d-4d58-b93a-e4b448a1e388
- MAG_Thunder_InflictDazeOnThunderDamage_Ring
---

# Ring of Spiteful Thunder

The Ring of Spiteful Thunder is a uncommon [Ring](../other/rings.md) that may [Daze](../../conditions/dazed.md) [Reverberating](../../conditions/reverberation.md) creatures upon which the wearer deals [Thunder](../../core-rules/damage-types/thunder.md) damage.

When you slip this ring on your hand and flex your fingers, a boom of discontented thunder grumbles in the air around you.

## Properties

- [Rings](../other/rings.md)
- Rarity: Uncommon
- Weight: 0.05 kg (0.1 lb)
- Price: 40 gp / 210 gp (Honour mode only)
- UID `MAG_Thunder_InflictDazeOnThunderDamage_Ring` UUID `5c05ff73-9d0d-4d58-b93a-e4b448a1e388` Stats `MAG_Thunder_InflictDazeOnThunderDamage_Ring`

### Special

The wearer of this item gains:

- **[Spiteful Thunder](../../features/passive/spiteful-thunder.md)**: When the wearer deals damage*[[See: Bugs](../../features/passive/spiteful-thunder.md)]* to a [Reverberating](../../conditions/reverberation.md) creature, it becomes [Dazed](../../conditions/dazed.md) unless it succeeds a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md).

## Condition: Dazed

**[Dazed](../../conditions/dazed.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Has [Disadvantage](../../core-rules/advantage.md) on [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throws](../../core-rules/saving-throws.md), can't take [Reactions](../../core-rules/resources.md), and loses the [Dexterity](../../core-rules/abilities/dexterity.md) bonus to their [Armour Class](../../core-rules/armour-class.md).
- Removed if an ally [Helps](../../features/actions/help.md) this creature.

## Where to find

- [Moonrise Towers](../../locations/moonrise-towers.md) X: -174 Y: -179: Sold by [Roah Moonglow](../../creatures/roah-moonglow.md) on the main floor

## Notes

- This ring pairs well with [conditions which inflict disadvantage on constitution saving throws](../../lists/list-of-features-and-items-that-affect-saving-throws.md) (e.g., [Bleeding](../../conditions/bleeding.md)), and [items which inflict reverberation](../../conditions/reverberation.md) (e.g., [Boots of Stormy Clamour](../footwear/boots-of-stormy-clamour.md)).

*Notes included from [Spiteful Thunder](../../features/passive/spiteful-thunder.md):*

- Spiteful Thunder can be used to inflict Dazed every turn with minimal effort. Dazed makes it more difficult for enemies to save against [certain spells](../../spells/lists/list-of-spell-saving-throws.md) like [Tasha's Hideous Laughter](../../spells/level-1/tashas-hideous-laughter.md). This can be very helpful against boss enemies with [Legendary Resistance](https://bg3.wiki/wiki/Legendary_Resistance_(condition)) and [Magic Resistance](../../features/passive/magic-resistance.md).
- The saving throw is hidden and not shown in the combat log.

## Bugs

- If a hireling is dismissed with the Ring of Spiteful Thunder equipped, then they are later resummoned, the ring will have turned into a nonmagical version of itself. This is due to the item template not including the ring's `Stats` entry.

*Bugs included from [Spiteful Thunder](../../features/passive/spiteful-thunder.md):*

- Spiteful Thunder requires targets affected by [Reverberation](../../conditions/reverberation.md) to make a save upon receiving *any* type of damage from the wearer, not just [Thunder](../../core-rules/damage-types/thunder.md).
