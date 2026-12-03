---
id: valiant-defence
title_en: Valiant Defence
section: features/actions
source_url: https://bg3.wiki/wiki/Valiant_Defence
source_revision: 415468
source_lastmod: '2026-11-24T05:43:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
uids:
- Interrupt_CombatInspiration_Damage
- Interrupt_CombatInspiration_Damage_d8
- Interrupt_CombatInspiration_Damage_d10
- BardicInspiration
properties:
  Cost: Bardic Inspiration
---

# Valiant Defence

**Valiant Defence** is a reaction granted by having a [Combat Inspiration](combat-inspiration.md).

## Description

Add a +1d6 bonus to your [Saving Throw](../../core-rules/saving-throws.md) or [Armour Class](../../core-rules/armour-class.md).

You will expend your [Combat Inspiration](../../conditions/combat-inspiration-condition.md) when the effect triggers.

## Properties

- **Cost**: [Bardic Inspiration](../other/bardic-inspiration-resource.md)

## At higher levels

When the [College of Valour](../../classes/subclasses/college-of-valour.md) [Bard](../../classes/bard.md) reaches Level 5, the bonus increases to +1d8

When the [College of Valour](../../classes/subclasses/college-of-valour.md) [Bard](../../classes/bard.md) reaches Level 10, the bonus increases to +1d10

## Technical details

UIDs

`Interrupt_CombatInspiration_Damage`

`Interrupt_CombatInspiration_Damage_d8`

`Interrupt_CombatInspiration_Damage_d10`

Interrupt Contexts

`OnPostRoll`

Enable Contexts

`OnStatusApplied`, `OnStatusRemoved`

Stack

`BardicInspiration`

## How to learn

Granted by conditions:

- [Combat Inspiration](../../conditions/combat-inspiration-condition.md)

## Notes

- *Valiant Defence* is only available as long as the [Combat Inspiration](../../conditions/combat-inspiration-condition.md) condition is active.
