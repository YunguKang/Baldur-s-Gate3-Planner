---
id: expert-stitching
title_en: Expert Stitching
section: features/actions
source_url: https://bg3.wiki/wiki/Expert_Stitching
source_revision: 287660
source_lastmod: '2026-11-28T13:27:52Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
uids:
- Target_SHA_Ghoul_ExpertStitching
- Target_SHA_Ghoul_ExpertStitching_Hardcore
properties:
  Cost: Action
  'Healing: 33': 33 Healing
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: Flesh only'
---

# Expert Stitching

**Expert Stitching** is a class action which allows [Ghoul Medics](../../creatures/ghoul-medic.md) to repair [Flesh](../../creatures/flesh.md). It is only usable after Flesh goes [Berserk](../../conditions/berserk-condition.md) and heals it for 33 [Hit Points](../../core-rules/hit-points.md). Counterintuitively, this amount is reduced to 22 [Hit Points](../../core-rules/hit-points.md) on [Tactician](../../core-rules/difficulty.md) difficulty and higher.

## Description

Stitch up a flesh golem to heal it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Healing: 33**: 33 [Healing](../../core-rules/healing.md)
- **Details**
  - Melee: 1.5 m (5 ft)
  - Targets: [Flesh](../../creatures/flesh.md) only

## Technical details

UIDs

`Target_SHA_Ghoul_ExpertStitching`

Normal version which heals 33 HP

`Target_SHA_Ghoul_ExpertStitching_Hardcore`

Tactician version which heals only 22 HP

Spell flags

[IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Ghoul Medic](../../creatures/ghoul-medic.md)
