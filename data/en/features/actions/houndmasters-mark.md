---
id: houndmasters-mark
title_en: Houndmaster's Mark
section: features/actions
source_url: https://bg3.wiki/wiki/Houndmaster's_Mark
source_revision: 438324
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bugs
uids:
- Target_LOW_Houndmaster_HoundmastersMark
properties:
  Cost: Bonus Action
  Details: 'Range: 18 m (60 ft)'
---

# Houndmaster's Mark

**Houndmaster's Mark** is a special version of [Hunter's Mark](../../spells/level-1/hunters-mark.md) exclusive to [Houndmaster Pol](https://bg3.wiki/wiki/Houndmaster_Pol). This action applies a mark to a target which reduces its armour class by 3. Whenever the houndmaster's dogs ([Zina](../../creatures/zina.md), [Gordis](../../creatures/gordis.md), and [Rocky](../../creatures/rocky.md)) damage the marked target, they gain temporary hit points and a [Prey Essence](../../conditions/prey-essence.md). This essence can then be transferred to the houndmaster to empower his [Grave Shot](grave-shot.md).

## Description

Your target becomes [Marked](https://bg3.wiki/wiki/Houndmaster's_Prey_(condition)).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**: Range: 18 m (60 ft)

## Technical details

UID

`Target_LOW_Houndmaster_HoundmastersMark`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Houndmaster's Prey

**[Houndmaster's Prey](../../conditions/houndmasters-prey.md)**

Duration: 2 turns

- Affected entity receives -3 to its [Armour Class](../../core-rules/armour-class.md)
- When a Houndmaster's dog ([Zina](../../creatures/zina.md), [Gordis](../../creatures/gordis.md), [Rocky](../../creatures/rocky.md)) hits the target, it gains [Prey Essence](../../conditions/prey-essence.md), gaining 30 [Temporary Hit Points](../../core-rules/hit-points.md).

## How to learn

Used by creatures: [Houndmaster Pol](https://bg3.wiki/wiki/Houndmaster_Pol)

## Notes

- After applying the mark, there is a 4 round grace period before the houndmaster can reapply it to the same creature. Otherwise, he is unlimited in his use of this action and can apply it a new creature each round.

## Bugs

- This action inherits the tooltip from [Hunter's Mark](../../spells/level-1/hunters-mark.md) and some information shown is not true. In particular, it does not grant increased damage.
