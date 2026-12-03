---
id: damsel-in-distress
title_en: Damsel in Distress
section: features/actions
source_url: https://bg3.wiki/wiki/Damsel_in_Distress
source_revision: 381260
source_lastmod: '2026-11-28T13:27:49Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
uids:
- Shout_HAG_SpawnDoubles_MayrinaIllusion
properties:
  Cost: Action
  Details: 'Recharge: Per combat'
---

# Damsel in Distress

**Damsel in Distress** is a special action used by [Auntie Ethel](../../creatures/auntie-ethel.md) which disguises her as [Mayrina](../../creatures/mayrina.md) and teleports them both to new spots around the arena.

## Description

Better choose the right one, dearie.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**: Recharge: Per combat

## Technical details

UID

`Shout_HAG_SpawnDoubles_MayrinaIllusion`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Grants:

- [Sinister Strike](sinister-strike.md)

## Condition: Hag's Trickery

**[Hag's Trickery](../../conditions/hags-trickery.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Is this Ethel - or an illusion?

## How to learn

Used by creatures: [Auntie Ethel](../../creatures/auntie-ethel.md)

## Notes

- This action disguises [Auntie Ethel](../../creatures/auntie-ethel.md) as [Mayrina](../../creatures/mayrina.md), applies [Hag's Trickery](../../conditions/hags-trickery.md) to both of them, and then shuffles their positions on the battlefield. Ethel can be immediately distinguished from the real Mayrina in a few ways:
  - The real Mayrina will have a listed weight of 77 kg / 154 lb while the disguise will show as the default 75 kg / 150 lb.
  - The real Mayrina has [weapon proficiencies](../../core-rules/proficiency.md) from [Civil Militia](../passive/civil-militia.md) while Ethel does not.
- In addition, the behaviour of the real Mayrina and disguised Ethel will differ. Mayrina will cower in place, but Ethel will approach the party and then break her disguise with [Sinister Strike](sinister-strike.md).
- Any conditions affecting Ethel will be dispelled by this action so lingering effects like [Hunter's Mark Quarry](../../conditions/hunters-mark-quarry.md) *cannot* be used to find Ethel.
- Auntie Ethel's disguise dissipates once damaged.
