---
id: improved-bardic-inspiration-condition
title_en: Improved Bardic Inspiration (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Improved_Bardic_Inspiration_(condition)
source_revision: 446894
source_lastmod: '2026-11-28T13:57:12Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No status properties (temp)
- Has stack priority
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- SCE_TIEFLINGFOLLOWUP_BARDIC_INSPIRATION
- BARDIC_INSPIRATION
- Interrupt_BardicInspiration_Attack
- Interrupt_BardicInspiration_Attack
---

# Improved Bardic Inspiration (condition)

> See also: [Improved Bardic Inspiration (disambiguation)](https://bg3.wiki/wiki/Improved_Bardic_Inspiration_(disambiguation))

**Improved Bardic Inspiration**

- Can use their Bardic Inspiration to add a +1d12 bonus to the next [Attack Roll](../core-rules/attacks.md), [Ability Check](../core-rules/abilities.md), or [Saving Throw](../core-rules/saving-throws.md).

## Technical details

UID

`SCE_TIEFLINGFOLLOWUP_BARDIC_INSPIRATION`

[Stack ID](../core-rules/conditions.md): `BARDIC_INSPIRATION`

[Stack priority](../core-rules/conditions.md): 0

## Passive: Improved Bardic Inspiration: Attack Roll or Ability Check

[Improved Bardic Inspiration: Attack Roll or Ability Check](../features/passive/improved-bardic-inspiration-attack-roll-or-ability-check.md)

Add a +1d12 bonus to your next [Attack Roll](../core-rules/attacks.md) or [Ability Check](../core-rules/abilities.md).

- Toggleable

## Passive: Improved Bardic Inspiration: Saving Throw

[Improved Bardic Inspiration: Saving Throw](../features/passive/improved-bardic-inspiration-saving-throw.md)

Add a +1d12 bonus to your next [Saving Throw](../core-rules/saving-throws.md).

- Toggleable

## Reaction: Bardic Attack

[Bardic Attack](../features/actions/bardic-attack.md) (Bardic Inspiration)

Add a +1d6 bonus to your [Attack Roll](../core-rules/attacks.md).

You will expend your [Bardic Inspiration](https://bg3.wiki/wiki/Bardic_Inspiration_(Condition)).

- UID `Interrupt_BardicInspiration_Attack`

## Reaction: Bardic Attack

[Bardic Attack](../features/actions/bardic-attack.md) (Bardic Inspiration)

Add a +1d6 bonus to your [Attack Roll](../core-rules/attacks.md).

You will expend your [Bardic Inspiration](https://bg3.wiki/wiki/Bardic_Inspiration_(Condition)).

- UID `Interrupt_BardicInspiration_Attack`

## Bugs

- Due to a coding error, this condition also grants the Bardic Inspiration resource and reactions of a d6 Bardic Inspiration. Using one of the reactions expends the Bardic Inspiration charge but does not remove the Improved Bardic Inspiration condition, leaving non-bard characters with an empty, nonreplenishable Bardic Inspiration charge slot until the condition is expended.

## Sources of Improved Bardic Inspiration

- [Improved Bardic Inspiration (class action)](../features/actions/improved-bardic-inspiration-class-action.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `BARDIC_INSPIRATION`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Bardic Inspiration](bardic-inspiration-condition.md) | • Can use their Bardic Inspiration to add a +1d6 bonus to the next [Attack Roll](../core-rules/attacks.md), [Ability Check](../core-rules/abilities.md), or [Saving Throw](../core-rules/saving-throws.md).<br>• Bonus depends on originating [Bard's](../classes/bard.md) level |
| [Combat Inspiration](combat-inspiration-condition.md) | • Can use their Bardic Inspiration to add a +1d6 bonus to their next [Attack Roll](../core-rules/attacks.md), [Ability Check](../core-rules/abilities.md), or [Saving Throw](../core-rules/saving-throws.md).<br>• They can also choose a +1d6 bonus to the damage their next weapon attack deals, or to their [Armour Class](../core-rules/armour-class.md) for one attack<br>• Bonus depends on the originating [Bard's](../classes/bard.md) level |
| Improved Bardic Inspiration | • Can use their Bardic Inspiration to add a +1d12 bonus to the next [Attack Roll](../core-rules/attacks.md), [Ability Check](../core-rules/abilities.md), or [Saving Throw](../core-rules/saving-throws.md). |
