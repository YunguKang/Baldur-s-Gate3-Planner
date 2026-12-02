---
id: bonespike-garb
title_en: Bonespike Garb
section: equipment/armour
source_url: https://bg3.wiki/wiki/Bonespike_Garb
source_revision: 416654
source_lastmod: '2026-10-27T22:13:44Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Equipment pages with galleries
- Bugs
- Clothing
- Very rare items
- Sources of damage reduction
- Sources of Temporary HP
- Sources of Piercing damage
- Bonespike set
- Self-Heal set
uids:
- MAG_BarbMonk_Cloth_B_1
- 7cca51a5-bfa6-4c65-b2d9-ef0167762a19
- MAG_Barbarian_BoneSpike_Armor
---

# Bonespike Garb

Bonespike Garb is a very rare piece of [Clothing](clothing.md) that grants temporary hit points when using [Rage](../../features/actions/rage.md), and reduces incoming damage by 2. Attackers receive Piercing damage when the wearer is struck.

Sharp juts and knobbly nodules of bone stud this armour, as if something ancient sank its teeth deep into the leather and they got stuck there.

## Properties

10

[Armour Class](../../core-rules/armour-class.md) + [Dexterity modifier](../../core-rules/abilities/dexterity.md)

- [Clothing](clothing.md)
- Rarity: Very rare
- Weight: 1.8 kg (3.6 lb)
- Price: 1600 gp
- UID `MAG_BarbMonk_Cloth_B_1` UUID `7cca51a5-bfa6-4c65-b2d9-ef0167762a19` Stats `MAG_Barbarian_BoneSpike_Armor`

### Special

The wearer of this item gains:

- **[Slabjaw Determination](../../features/passive/slabjaw-determination.md)**: You gain 15 [temporary hit points](../../core-rules/hit-points.md) whenever you [Rage](../../features/actions/rage.md).

- **[Exoskeletal Endurance](../../features/passive/exoskeletal-endurance.md)**: Reduce all incoming damage by **2**. When the wearer is struck by a melee attack, the attacker takes [Constitution modifier](../../core-rules/abilities/constitution.md) [Piercing](../../core-rules/damage-types/piercing.md) damage.

## Where to find

- [Rivington General](../../locations/rivington-general.md) X: 7 Y: -35: Sold by [Exxvikyap](https://bg3.wiki/wiki/Exxvikyap) in [Rivington](../../locations/rivington.md) during [Act Three](../../quests/acts/act-three.md)

## Bugs

*Bugs included from [Slabjaw Determination](../../features/passive/slabjaw-determination.md):*

- The temporary hit points only have a `StackPriority` of 1, and as such are overridden by any other source of temporary hit points that have a `StackPriority` of 1 or higher, even if the new source is of a lesser value.
