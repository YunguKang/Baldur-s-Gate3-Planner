---
id: potent-robe
title_en: Potent Robe
section: equipment/armour
source_url: https://bg3.wiki/wiki/Potent_Robe
source_revision: 433848
source_lastmod: '2026-10-27T22:13:44Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Equipment pages with galleries
- Bugs
- Clothing
- Very rare items
- Cantrip set
- Self-Heal set
uids:
- MAG_CharismaCaster_Robe
- 1e64badf-4898-4169-9b02-3910518dc73d
- MAG_CharismaCaster_Robe
---

# Potent Robe

The Potent Robe is a very rare piece of [Clothing](clothing.md) that uses the wearer's Charisma modifier to increase their cantrips' damage as well as give them temporary hit points.

This robe is a difficult look to pull off unless one is blessed with an otherwordly charisma.

## Properties

10

[Armour Class](../../core-rules/armour-class.md) + [Dexterity modifier](../../core-rules/abilities/dexterity.md)

- [Clothing](clothing.md)
- Rarity: Very rare
- Weight: 1.8 kg (3.6 lb)
- Price: 1600 gp
- UID `MAG_CharismaCaster_Robe` UUID `1e64badf-4898-4169-9b02-3910518dc73d` Stats `MAG_CharismaCaster_Robe`

### Special

The wearer of this item gains:

- [Armour Class](../../core-rules/armour-class.md) +1

- **[Gregarious Caster](../../features/passive/gregarious-caster.md)**: Your [cantrips](../../spells/lists/list-of-cantrips.md) deal additional damage equal to your [Charisma](../../core-rules/abilities/charisma.md) Modifier.

- **[Well-Liked and Well-Fortified](../../features/passive/well-liked-and-well-fortified.md)**: At the beginning of the wearer's turn, the robe activates, granting them [Temporary Hit Points](../../core-rules/hit-points.md) equal to their [Charisma](../../core-rules/abilities/charisma.md) Modifier.

## Where to find

- [Last Light Inn](../../locations/last-light-inn.md) X: -56 Y: 141: Rewarded by [Alfira](../../creatures/alfira.md) for successfully completing [Rescue the Tieflings](https://bg3.wiki/wiki/Rescue_the_Tieflings)

## Notes

- Alfira must be alive to receive this item. Although the quest can technically be completed with her dead, there is no one else to provide this specific reward. The only way to obtain this robe as the [Dark Urge](../../creatures/the-dark-urge-origin.md) is to knock Alfira out (in [Act One](../../quests/acts/act-one.md)) by using non-lethal attacks prior to actually going to sleep on the night she appears at camp, thereby forcing a substitute, [Quil](../../creatures/quil-grootslang.md), to appear and be murdered in her place as a victim of the Dark Urge.

*Notes included from [Gregarious Caster](../../features/passive/gregarious-caster.md):*

- **Gregarious Caster** stacks with similar effects such as the [Draconic Bloodline](../../classes/subclasses/draconic-bloodline.md) [Sorcerer](../../classes/sorcerer.md)'s [Elemental Affinity](../../features/passive/elemental-affinity-damage.md) feature and the [Necklace of Elemental Augmentation](../amulets/necklace-of-elemental-augmentation.md), leading to the ability modifier potentially being added to the damage of certain spells several times. It also stacks with Warlock's [Agonising Blast](../../features/passive/agonising-blast.md).

## Bugs

*Bugs included from [Well-Liked and Well-Fortified](../../features/passive/well-liked-and-well-fortified.md):*

- The temporary hit points from **Well-Liked and Well-Fortified** only have a `StackPriority` of 1, and as such are overridden by any other source of temporary hit points that have a `StackPriority` of 1 or higher, even if the new source is of a lesser value.
