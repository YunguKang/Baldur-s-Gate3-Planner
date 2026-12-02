---
id: bardic-attack
title_en: Bardic Attack
section: features/actions
source_url: https://bg3.wiki/wiki/Bardic_Attack
source_revision: 415366
source_lastmod: '2026-11-24T05:43:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
uids:
- Interrupt_BardicInspiration_Attack
- Interrupt_BardicInspiration_Attack_d8
- Interrupt_BardicInspiration_Attack_d10
- BardicInspiration
properties:
  Cost: Bardic Inspiration
---

# Bardic Attack

**Bardic Attack** is a reaction granted by having a [Bardic Inspiration](https://bg3.wiki/wiki/Bardic_Inspiration_(resource)).

## Description

Add a +1d6 bonus to your [Attack Roll](https://bg3.wiki/wiki/Attack_Roll).

You will expend your [Bardic Inspiration](https://bg3.wiki/wiki/Bardic_Inspiration_(condition)).

## Properties

- **Cost**: [Bardic Inspiration](https://bg3.wiki/wiki/Bardic_Inspiration_(resource))

## At higher levels

When the [Bard](https://bg3.wiki/wiki/Bard) reaches Level 5, the bonus increases to +1d8

When the [Bard](https://bg3.wiki/wiki/Bard) reaches Level 10, the bonus increases to +1d10

## Technical details

UIDs

`Interrupt_BardicInspiration_Attack`

`Interrupt_BardicInspiration_Attack_d8`

`Interrupt_BardicInspiration_Attack_d10`

Interrupt Contexts

`OnPostRoll`

Enable Contexts

`OnStatusApplied`, `OnStatusRemoved`

Stack

`BardicInspiration`

## How to learn

Granted by conditions:

- [Bardic Inspiration](https://bg3.wiki/wiki/Bardic_Inspiration_(condition))

## Notes

- *Bardic Attack* is only available as long as the [Bardic Inspiration](https://bg3.wiki/wiki/Bardic_Inspiration_(condition)) condition is active.
