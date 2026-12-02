---
id: valiant-damage
title_en: Valiant Damage
section: features/actions
source_url: https://bg3.wiki/wiki/Valiant_Damage
source_revision: 415467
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
  'Damage: 1~6': 1d6 Physical
---

# Valiant Damage

**Valiant Damage** is a reaction granted by having a [Combat Inspiration](https://bg3.wiki/wiki/Combat_Inspiration).

## Description

Add an additional +1d6 damage to your weapon attack.

You will expend your [Combat Inspiration](https://bg3.wiki/wiki/Combat_Inspiration_(condition)) when the effect triggers.

## Properties

- **Cost**: [Bardic Inspiration](https://bg3.wiki/wiki/Bardic_Inspiration_(resource))
- **Damage: 1~6**: 1d6 [Physical](https://bg3.wiki/wiki/Physical)

## At higher levels

When the [College of Valour](https://bg3.wiki/wiki/College_of_Valour) [Bard](https://bg3.wiki/wiki/Bard) reaches Level 5, the bonus increases to +1d8

When the [College of Valour](https://bg3.wiki/wiki/College_of_Valour) [Bard](https://bg3.wiki/wiki/Bard) reaches Level 10, the bonus increases to +1d10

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

- [Combat Inspiration](https://bg3.wiki/wiki/Combat_Inspiration_(condition))

## Notes

- *Valiant Damage* is only available as long as the [Combat Inspiration](https://bg3.wiki/wiki/Combat_Inspiration_(condition)) condition is active.
