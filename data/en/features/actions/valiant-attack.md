---
id: valiant-attack
title_en: Valiant Attack
section: features/actions
source_url: https://bg3.wiki/wiki/Valiant_Attack
source_revision: 415466
source_lastmod: '2026-11-24T05:43:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
uids:
- Interrupt_CombatInspiration_Attack
- Interrupt_CombatInspiration_Attack_d8
- Interrupt_CombatInspiration_Attack_d10
- BardicInspiration
properties:
  Cost: Bardic Inspiration
---

# Valiant Attack

**Valiant Attack** is a reaction granted by having a [Combat Inspiration](https://bg3.wiki/wiki/Combat_Inspiration).

## Description

Add a +1d6 bonus to your [Attack Roll](https://bg3.wiki/wiki/Attack_Roll).

You will expend your [Combat Inspiration](https://bg3.wiki/wiki/Combat_Inspiration_(condition)) when the effect triggers.

## Properties

- **Cost**: [Bardic Inspiration](https://bg3.wiki/wiki/Bardic_Inspiration_(resource))

## At higher levels

When the [College of Valour](https://bg3.wiki/wiki/College_of_Valour) [Bard](https://bg3.wiki/wiki/Bard) reaches Level 5, the bonus increases to +1d8

When the [College of Valour](https://bg3.wiki/wiki/College_of_Valour) [Bard](https://bg3.wiki/wiki/Bard) reaches Level 10, the bonus increases to +1d10

## Technical details

UIDs

`Interrupt_CombatInspiration_Attack`

`Interrupt_CombatInspiration_Attack_d8`

`Interrupt_CombatInspiration_Attack_d10`

Interrupt Contexts

`OnPostRoll`

Enable Contexts

`OnStatusApplied`, `OnStatusRemoved`

Stack

`BardicInspiration`

## How to learn

Granted by conditions:

- [Combat Inspiration](https://bg3.wiki/wiki/Combat_Inspiration_(condition))

## Notes

- *Valiant Attack* is only available as long as the [Combat Inspiration](https://bg3.wiki/wiki/Combat_Inspiration_(condition)) condition is active.
