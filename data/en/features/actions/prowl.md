---
id: prowl
title_en: Prowl
section: features/actions
source_url: https://bg3.wiki/wiki/Prowl
source_revision: 428516
source_lastmod: '2026-11-28T13:25:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
uids:
- Shout_Prowl_Panther
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Recharge: Short rest'
---

# Prowl

**Prowl** is a [Wild Shape: Panther](wild-shape-panther.md) Action. Panthers use this ability to turn invisible and stalk their prey.

## Description

Turn [Invisible](../../conditions/invisible.md) while stalking your prey. While Invisible, your first attack deals an additional 1d8 damage.

Invisibility ends early if you attack, cast another spell, take an action, or take damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Shout_Prowl_Panther`

Spell flags

[IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), UnavailableInDialogs, Wildshape

## Condition: Invisible

**[Invisible](../../conditions/invisible.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Has [Advantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and imposes [Disadvantage](../../core-rules/advantage.md) on enemy Attack Rolls.

Invisibility ends early if the invisible entity attacks, casts another spell, interacts with an object, takes an action or bonus action, or is damaged.

## Condition: Prowling

**[Prowling](https://bg3.wiki/wiki/Prowling)**

Duration: Until [long rest](../../core-rules/resting.md)

- Stalking its prey.
- While [Invisible](../../conditions/invisible.md), the affected entity's next attack deals additional 1d8 damage.

## How to learn

Used by creatures: [Wild Shape: Panther](wild-shape-panther.md)

## Notes

- Though not stated in the description, Prowl is usable once per short rest per Wild Shape charge. If the druid returns to their normal form and transforms into a panther again, Prowl refreshes without a short rest.

## Bugs

- Due to an oversight in the code, when a druid of level 8 or higher uses Prowl, any condition lost or gained, including hidden ones, removes both [Invisible](../../conditions/invisible.md) and [Prowling](https://bg3.wiki/wiki/Prowling).
