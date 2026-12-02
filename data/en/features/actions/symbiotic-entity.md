---
id: symbiotic-entity
title_en: Symbiotic Entity
section: features/actions
source_url: https://bg3.wiki/wiki/Symbiotic_Entity
source_revision: 423807
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Wild Shape actions
- Bugs
- Sources of Temporary HP
uids:
- Shout_SymbioticEntity
properties:
  Cost: Action + Wild Shape Charge
  Details:
  - 'Range: Self'
  - 'Duration: Until long rest'
---

# Symbiotic Entity

**Symbiotic Entity** is a [Circle of the Spores](../../classes/subclasses/circle-of-the-spores.md) druid class action. Instead of transforming into a beast, these druids can spend a [Wild Shape Charge](../other/wild-shape-charge.md) to enter [Symbiotic Entity](../../conditions/symbiotic-entity-condition.md) form. In this form, they gain temporary hit points and deal additional [Necrotic](../../core-rules/damage-types/necrotic.md) damage with weapon or unarmed attacks and [Halo of Spores](halo-of-spores.md). It is lost when the temporary hit points are depleted.

## Description

Gain 4 [temporary hit points](../../core-rules/hit-points.md) per [Druid](../../classes/druid.md) level and deal an additional 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md) damage with weapon or unarmed attacks while you have them. Cast [Halo of Spores](halo-of-spores.md) with double damage.

Symbiotic Entity ends early if you use [Wild Shape](wild-shape.md).<br>Can only have temporary hit points from one source.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Wild Shape Charge](../other/wild-shape-charge.md)
- **Details**
  - Range: Self
  - Duration: Until [long rest](../../core-rules/resting.md)

## At higher levels

At level 10, [Spreading Spores](spreading-spores.md) can be cast while in this form.

## Technical details

UID

`Shout_SymbioticEntity`

## Condition: Symbiotic Entity

**[Symbiotic Entity](../../conditions/symbiotic-entity-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Affected entity has gained 4 Temporary Hit Points per [Druid](../../classes/druid.md) level, its melee weapon or unarmed attacks deal an additional 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md) damage, and it deals double damage with [Halo of Spores](halo-of-spores.md). *[[See: Bugs](../../conditions/symbiotic-entity-condition.md)]*
- Ends early if the entity uses [Wild Shape](wild-shape.md).

## How to learn

Classes:

- Class level 2: [Circle of the Spores](../../classes/subclasses/circle-of-the-spores.md)

## Notes

- Symbiotic Entity does not count as being wild shaped for the purposes of [Wild Strike](../passive/wild-strike.md), so it does not grant extra attacks in this form.
- While active, other sources of temporary hit points (such as [Vital Conduit Boots](../../equipment/footwear/vital-conduit-boots.md)) replenish missing Symbiotic Entity hit points, but cannot exceed its cap.
- [Shapeshifter's Boon Ring](../../equipment/rings/shapeshifters-boon-ring.md) is not triggered by Symbiotic Entity, and thus does not provide the bonus to ability checks.

## Bugs

- Despite the tooltip warning, the condition which grants the temporary hit points does not use the "TEMPORARY_HP" `StackId` and thus may be active on a character in addition to other sources of temporary hit points. In this case, the character will receive the temporary hit points from the highest source, while any lower sources will be used to replenish any lost temporary hit points from the highest source.
- Despite the tooltip saying this ability only affects melee weapon attacks, it affects ranged weapon attacks as well.

## Related items

- [Armour of the Sporekeeper](../../equipment/armour/armour-of-the-sporekeeper.md) - Grants additional actions usable only while in Symbiotic Entity form.
