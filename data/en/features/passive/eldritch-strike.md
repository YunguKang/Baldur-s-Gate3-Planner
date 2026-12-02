---
id: eldritch-strike
title_en: Eldritch Strike
section: features/passive
source_url: https://bg3.wiki/wiki/Eldritch_Strike
source_revision: 432475
source_lastmod: '2026-11-28T13:22:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- EldritchStrike
---

# Eldritch Strike

**Eldritch Strike** is a [passive feature](../../core-rules/passive-feature.md) available to [Eldritch Knights](../../classes/subclasses/eldritch-knight.md). It causes a creature to have [Disadvantage](../../core-rules/advantage.md) on its next [Saving Throw](../../core-rules/saving-throws.md) against the Eldritch Knight, whenever the Eldritch Knight hits it with a weapon attack.

## Description

When you hit a creature with a weapon attack, it has [Disadvantage](../../core-rules/advantage.md) on its next [Saving Throw](../../core-rules/saving-throws.md) against a spell you cast before the end of your next turn.

## Technical details

UID

`EldritchStrike`

Property flags: Highlighted

Stats functor context: `OnAttack`

## Condition: Stricken with Eldritch Inertia

**[Stricken with Eldritch Inertia](https://bg3.wiki/wiki/Stricken_with_Eldritch_Inertia)**

Duration: 2 turns

- Affected entity has [Disadvantage](../../core-rules/advantage.md) on its next [Saving Throw](../../core-rules/saving-throws.md) against a spell cast by the source of the condition.

## How to learn

Classes:

- Class level 10: [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

## Bugs

- Despite the description stating it affects the "next spell", this condition affects *all* saving throws caused by the Eldritch Knight until it expires. This applies also to non-spell sources such as [weapon actions](../actions/weapon-actions.md), weapon passives like [Blood-Curdling Emission](blood-curdling-emission.md), [illithid powers](../illithid-powers/illithid-powers.md), etc.
