---
id: rally
title_en: Rally
section: features/actions
source_url: https://bg3.wiki/wiki/Rally
source_revision: 444255
source_lastmod: '2026-11-28T13:21:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Combat manoeuvres
uids:
- Target_Rally
properties:
  Cost: Bonus Action + Superiority Die
  Healing: 8 Temporary Healing
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Targets: 1 allied creature'
  - 'Duration: 5 turns'
---

# Rally

**Rally** is a [Battle Master](../../classes/subclasses/battle-master.md) fighter bonus action. This combat manoeuvre allows the Battlemaster to inspire an ally and grant them additional temporary hit points.

## Description

Expend a superiority die to bolster the resolve of a friendly creature. It gains an additional 8 [temporary hit points](../../core-rules/hit-points.md).

Can only have temporary hit points from one source.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Superiority Die](../other/superiority-die.md)
- **Healing**: 8 Temporary [Healing](../../core-rules/healing.md)
- **Details**
  - Range: 18 m (60 ft)
  - Targets: 1 allied creature
  - Duration: 5 turns

## Technical details

UID

`Target_Rally`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Rallied

**[Rallied](../../conditions/rallied.md)**

Duration: 5 turns

- Granted 8 [temporary hit points](../../core-rules/hit-points.md) by a friendly combatant's rallying cry.

## How to learn

Classes:

- Class level 3: [Battle Master](../../classes/subclasses/battle-master.md)

Granted by features:

- [Rally](../passive/rally-passive-feature.md)

## Notes

- This action will additionally bring [Downed](../../conditions/downed.md) allies back to 1 hit point before applying the temporary hit points.
- This manoeuvre does not improve at level 10 with the increased Superiority Die size.
