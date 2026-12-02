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

**Eldritch Strike** is a [passive feature](https://bg3.wiki/wiki/Passive_feature) available to [Eldritch Knights](https://bg3.wiki/wiki/Eldritch_Knight). It causes a creature to have [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on its next [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) against the Eldritch Knight, whenever the Eldritch Knight hits it with a weapon attack.

## Description

When you hit a creature with a weapon attack, it has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on its next [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) against a spell you cast before the end of your next turn.

## Technical details

UID

`EldritchStrike`

Property flags: Highlighted

Stats functor context: `OnAttack`

## Condition: Stricken with Eldritch Inertia

**[Stricken with Eldritch Inertia](https://bg3.wiki/wiki/Stricken_with_Eldritch_Inertia)**

Duration: 2 turns

- Affected entity has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on its next [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) against a spell cast by the source of the condition.

## How to learn

Classes:

- Class level 10: [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight)

## Bugs

- Despite the description stating it affects the "next spell", this condition affects *all* saving throws caused by the Eldritch Knight until it expires. This applies also to non-spell sources such as [weapon actions](https://bg3.wiki/wiki/Weapon_actions), weapon passives like [Blood-Curdling Emission](https://bg3.wiki/wiki/Blood-Curdling_Emission), [illithid powers](https://bg3.wiki/wiki/Illithid_powers), etc.
