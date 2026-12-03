---
id: bardic-defence
title_en: Bardic Defence
section: features/actions
source_url: https://bg3.wiki/wiki/Bardic_Defence
source_revision: 415367
source_lastmod: '2026-11-24T05:43:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
uids:
- Interrupt_BardicInspiration_SavingThrow
- Interrupt_BardicInspiration_SavingThrow_d8
- Interrupt_BardicInspiration_SavingThrow_d10
- BardicInspiration
properties:
  Cost: Bardic Inspiration
---

# Bardic Defence

**Bardic Defence** is a reaction granted by having a [Bardic Inspiration](../other/bardic-inspiration-resource.md).

## Description

Add a +1d6 bonus to your [Saving Throw](../../core-rules/saving-throws.md).

You will expend your [Bardic Inspiration](../../conditions/bardic-inspiration-condition.md).

## Properties

- **Cost**: [Bardic Inspiration](../other/bardic-inspiration-resource.md)

## At higher levels

When the [Bard](../../classes/bard.md) reaches Level 5, the bonus increases to +1d8

When the [Bard](../../classes/bard.md) reaches Level 10, the bonus increases to +1d10

## Technical details

UIDs

`Interrupt_BardicInspiration_SavingThrow`

`Interrupt_BardicInspiration_SavingThrow_d8`

`Interrupt_BardicInspiration_SavingThrow_d10`

Interrupt Contexts

`OnPostRoll`

Enable Contexts

`OnStatusApplied`, `OnStatusRemoved`

Stack

`BardicInspiration`

## How to learn

Granted by conditions:

- [Bardic Inspiration](../../conditions/bardic-inspiration-condition.md)

## Notes

- *Bardic Defence* is only available as long as the [Bardic Inspiration](../../conditions/bardic-inspiration-condition.md) condition is active.
