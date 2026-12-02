---
id: bardic-inspiration-class-action
title_en: Bardic Inspiration (class action)
section: features/actions
source_url: https://bg3.wiki/wiki/Bardic_Inspiration_(class_action)
source_revision: 416309
source_lastmod: '2026-11-28T13:23:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bardic Inspiration actions
- Bugs
uids:
- Target_BardicInspiration
properties:
  Cost: Bonus Action + Bardic Inspiration
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Targets: 1 ally that does not already have Bardic Inspiration'
---

# Bardic Inspiration (class action)

> This article is about the base bard class action. For other uses, see [Bardic Inspiration (disambiguation)](https://bg3.wiki/wiki/Bardic_Inspiration_(disambiguation)). For the unrelated gameplay mechanic that allows rerolling failed skill checks, see [Inspiration](../../core-rules/inspiration.md).

**Bardic Inspiration** is a [Bard](../../classes/bard.md) passive feature and class action. This ability allows a Bard to inspire their allies and influence the outcome of their rolls. At level 5 and onwards this feature is replaced with **Improved Bardic Inspiration**.

## Description

Inspire an ally to go beyond their capabilities with your performance. They can add a +1d6 bonus to their next [Attack Roll](../../core-rules/attacks.md), [Ability Check](../../core-rules/abilities.md), or [Saving Throw](../../core-rules/saving-throws.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Bardic Inspiration](../other/bardic-inspiration-resource.md)
- **Details**
  - Range: 18 m (60 ft)
  - Targets: 1 ally that does not already have [Bardic Inspiration](https://bg3.wiki/wiki/Bardic_Inspiration_(condition))

## At higher levels

- When the Bard reaches level 5, the bonus increases to +1d8.
- When the Bard reaches level 10, the bonus increases to +1d10.

## Technical details

UID

`Target_BardicInspiration`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag))

## Condition: Bardic Inspiration

**[Bardic Inspiration](https://bg3.wiki/wiki/Bardic_Inspiration_(condition))**

Duration: Until [long rest](../../core-rules/resting.md)

- Can use their Bardic Inspiration to add a +1d6 bonus to the next [Attack Roll](../../core-rules/attacks.md), [Ability Check](../../core-rules/abilities.md), or [Saving Throw](../../core-rules/saving-throws.md).
- Bonus depends on originating [Bard's](../../classes/bard.md) level

## How to learn

Classes:

- Class level 1: [Bard](../../classes/bard.md)

## Notes

- Helping [Alfira](../../creatures/alfira.md) play for the tiefling kids at the end of Act 2 allows the use of the unique **[Improved Bardic Inspiration](improved-bardic-inspiration-class-action.md)** class action once per long rest, costing only a bonus action. This functions similarly to Bardic Inspiration but uses a d12 and triggers via toggled passives, rather than reactions.

## Bugs

- When used to modify an attack roll with a +1d10 bonus, the Bardic Inspiration condition is not removed from the character.
- Bardic Inspiration may target a character who is already affected by the +1d10 version, wasting the effect as they do not stack.

## Related items

- [Blazer of Benevolence](../../equipment/armour/blazer-of-benevolence.md): When you inspire an ally using Bardic Inspiration, you gain 4 temporary hit points.
- [Boots of Brilliance](../../equipment/footwear/boots-of-brilliance.md): Play your instrument to restore one of your Bardic Inspiration slots (Recharge: Long Rest).
- [Cap of Curing](../../equipment/headwear/cap-of-curing.md): When you inspire an ally using Bardic Inspiration, they also regain 1d6 hit points.
- [Wondrous Gloves](../../equipment/handwear/wondrous-gloves.md): Your Armour Class increases by 1. In addition, if you have Bardic Inspiration, you gain 1 more use of it.
