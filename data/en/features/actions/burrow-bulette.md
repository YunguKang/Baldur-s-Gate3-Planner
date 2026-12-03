---
id: burrow-bulette
title_en: Burrow (Bulette)
section: features/actions
source_url: https://bg3.wiki/wiki/Burrow_(Bulette)
source_revision: 440444
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
uids:
- Target_Burrow_Bulette
properties:
  Cost: Action
  'Healing: 18~74': 8d8 + 10 Healing
  Details: 'Melee: 1.5 m (5 ft)'
---

# Burrow (Bulette)

> This article is about the version of the ability available to Bulettes. For other uses, see [Burrow (disambiguation)](https://bg3.wiki/wiki/Burrow_(disambiguation)).

**Burrow** is a [bulette](../../races/bulette.md) class action. It will use this ability after two rounds of combat to escape.[1]

## Description

Burrow into the ground to escape combat and recover hit points.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Healing: 18~74**: 8d8 + 10 [Healing](../../core-rules/healing.md)
- **Details**: Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Burrow_Bulette`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Bulette (creature)](../../creatures/bulette-creature.md)

## Notes

- The healing effect can be prevented with [Bone Chill](../../spells/level-0/bone-chill.md), thus preventing the bulette from healing between encounters.

## References

1. ↑ This behaviour is defined in `Mods/Gustav/Story/RawFiles/Goals/Act1_UND_Bulette.txt`. When combat with the bulette starts, a 12 second, or two round, timer starts (`UND_BULETTE_DESPAWNTIMER`). At the end of this timer, a flag is set which instructs the bulette to use this ability on its next turn.
