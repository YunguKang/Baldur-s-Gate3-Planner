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

**Symbiotic Entity** is a [Circle of the Spores](https://bg3.wiki/wiki/Circle_of_the_Spores) druid class action. Instead of transforming into a beast, these druids can spend a [Wild Shape Charge](https://bg3.wiki/wiki/Wild_Shape_Charge) to enter [Symbiotic Entity](https://bg3.wiki/wiki/Symbiotic_Entity_(condition)) form. In this form, they gain temporary hit points and deal additional [Necrotic](https://bg3.wiki/wiki/Necrotic) damage with weapon or unarmed attacks and [Halo of Spores](https://bg3.wiki/wiki/Halo_of_Spores). It is lost when the temporary hit points are depleted.

## Description

Gain 4 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points) per [Druid](https://bg3.wiki/wiki/Druid) level and deal an additional 1d6 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage with weapon or unarmed attacks while you have them. Cast [Halo of Spores](https://bg3.wiki/wiki/Halo_of_Spores) with double damage.

Symbiotic Entity ends early if you use [Wild Shape](https://bg3.wiki/wiki/Wild_Shape).<br>Can only have temporary hit points from one source.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Wild Shape Charge](https://bg3.wiki/wiki/Wild_Shape_Charge)
- **Details**
  - Range: Self
  - Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

## At higher levels

At level 10, [Spreading Spores](https://bg3.wiki/wiki/Spreading_Spores) can be cast while in this form.

## Technical details

UID

`Shout_SymbioticEntity`

## Condition: Symbiotic Entity

**[Symbiotic Entity](https://bg3.wiki/wiki/Symbiotic_Entity_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- Affected entity has gained 4 Temporary Hit Points per [Druid](https://bg3.wiki/wiki/Druid) level, its melee weapon or unarmed attacks deal an additional 1d6 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage, and it deals double damage with [Halo of Spores](https://bg3.wiki/wiki/Halo_of_Spores). *[[See: Bugs](https://bg3.wiki/wiki/Symbiotic_Entity_(condition)#Bugs)]*
- Ends early if the entity uses [Wild Shape](https://bg3.wiki/wiki/Wild_Shape).

## How to learn

Classes:

- Class level 2: [Circle of the Spores](https://bg3.wiki/wiki/Circle_of_the_Spores)

## Notes

- Symbiotic Entity does not count as being wild shaped for the purposes of [Wild Strike](https://bg3.wiki/wiki/Wild_Strike), so it does not grant extra attacks in this form.
- While active, other sources of temporary hit points (such as [Vital Conduit Boots](https://bg3.wiki/wiki/Vital_Conduit_Boots)) replenish missing Symbiotic Entity hit points, but cannot exceed its cap.
- [Shapeshifter's Boon Ring](https://bg3.wiki/wiki/Shapeshifter%27s_Boon_Ring) is not triggered by Symbiotic Entity, and thus does not provide the bonus to ability checks.

## Bugs

- Despite the tooltip warning, the condition which grants the temporary hit points does not use the "TEMPORARY_HP" `StackId` and thus may be active on a character in addition to other sources of temporary hit points. In this case, the character will receive the temporary hit points from the highest source, while any lower sources will be used to replenish any lost temporary hit points from the highest source.
- Despite the tooltip saying this ability only affects melee weapon attacks, it affects ranged weapon attacks as well.

## Related items

- [Armour of the Sporekeeper](https://bg3.wiki/wiki/Armour_of_the_Sporekeeper) - Grants additional actions usable only while in Symbiotic Entity form.
