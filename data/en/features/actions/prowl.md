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

**Prowl** is a [Wild Shape: Panther](https://bg3.wiki/wiki/Wild_Shape:_Panther) Action. Panthers use this ability to turn invisible and stalk their prey.

## Description

Turn [Invisible](https://bg3.wiki/wiki/Invisible) while stalking your prey. While Invisible, your first attack deals an additional 1d8 damage.

Invisibility ends early if you attack, cast another spell, take an action, or take damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - Range: Self
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## Technical details

UID

`Shout_Prowl_Panther`

Spell flags

[IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), UnavailableInDialogs, Wildshape

## Condition: Invisible

**[Invisible](https://bg3.wiki/wiki/Invisible)**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- Has [Advantage](https://bg3.wiki/wiki/Advantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and imposes [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on enemy Attack Rolls.

Invisibility ends early if the invisible entity attacks, casts another spell, interacts with an object, takes an action or bonus action, or is damaged.

## Condition: Prowling

**[Prowling](https://bg3.wiki/wiki/Prowling)**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- Stalking its prey.
- While [Invisible](https://bg3.wiki/wiki/Invisible), the affected entity's next attack deals additional 1d8 damage.

## How to learn

Used by creatures: [Wild Shape: Panther](https://bg3.wiki/wiki/Wild_Shape:_Panther)

## Notes

- Though not stated in the description, Prowl is usable once per short rest per Wild Shape charge. If the druid returns to their normal form and transforms into a panther again, Prowl refreshes without a short rest.

## Bugs

- Due to an oversight in the code, when a druid of level 8 or higher uses Prowl, any condition lost or gained, including hidden ones, removes both [Invisible](https://bg3.wiki/wiki/Invisible) and [Prowling](https://bg3.wiki/wiki/Prowling).
