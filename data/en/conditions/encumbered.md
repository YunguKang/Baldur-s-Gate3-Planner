---
id: encumbered
title_en: Encumbered
section: conditions
source_url: https://bg3.wiki/wiki/Encumbered
source_revision: 442784
source_lastmod: '2026-11-28T13:54:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups
- Has tick type
- No stack type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- ENCUMBERED_LIGHT
- ENCUMBERED
---

# Encumbered

**Encumbered**

- Carrying too much weight.
- [Movement Speed](../core-rules/resources.md) is reduced, and [Jump](../features/actions/jump.md) distance is halved.

## Technical details

UID

`ENCUMBERED_LIGHT`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `ENCUMBERED`

[Loses duration](../core-rules/conditions.md): N/A

[Stack priority](https://bg3.wiki/wiki/Stack_priority): 0

[More properties](https://bg3.wiki/wiki/Status_properties): [IgnoreResting](https://bg3.wiki/wiki/Status_properties/IgnoreResting)

## Sources of Encumbered

- A party member exceeding 80% of their [carrying capacity](../core-rules/carrying-capacity.md) receives this condition.

## Notes

- In addition to the listed effects, this condition slows down the character's walking animation.
- This condition does not actually reduce movement speed; it instead multiplies the cost of movement by 1.5 (equivalent to losing 3 m (10 ft) of movement for a character with a [Movement Speed](../core-rules/resources.md) of 9 m (30 ft)).

## Conditions with the same stack ID

Conditions with the

stack ID

ENCUMBERED

, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Encumbered | • Carrying too much weight.<br>• [Movement Speed](../core-rules/resources.md) is reduced, and [Jump](../features/actions/jump.md) distance is halved. |
| [Heavily Encumbered](heavily-encumbered.md) | • Carrying far too much weight.<br>• [Movement Speed](../core-rules/resources.md) heavily reduced, and you can no longer climb or [Jump](../features/actions/jump.md). You also have [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Ability Checks](../core-rules/abilities.md) and [Attack Rolls](../core-rules/attacks.md), as well as Strength, Dexterity, and Constitution [Saving Throws](https://bg3.wiki/wiki/Saving_Throw). |
