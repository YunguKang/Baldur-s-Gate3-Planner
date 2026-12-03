---
id: defy-villainy
title_en: Defy Villainy
section: features/passive
source_url: https://bg3.wiki/wiki/Defy_Villainy
source_revision: 432260
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Harpers_JhannylGloves_Passive
---

# Defy Villainy

**Defy Villainy** is a passive feature that automatically cures the wearer of certain conditions.

## Description

When the wearer becomes [Blinded](../../conditions/blinded.md), [Paralysed](../../conditions/paralysed.md) or [Poisoned](../../conditions/poisoned.md), they automatically cast [Lesser Restoration](../../spells/level-2/lesser-restoration.md) on themselves.

## Technical details

UID

`MAG_Harpers_JhannylGloves_Passive`

Stats functor context: `OnStatusApplied`

## Condition: Reactive Restoration

**[Reactive Restoration](../../conditions/reactive-restoration.md)**

- When [Blinded](../../conditions/blinded.md), [Paralysed](../../conditions/paralysed.md), or [Poisoned](../../conditions/poisoned.md), the affected entity is automatically [Restored](../../spells/level-2/lesser-restoration.md).

## How to learn

Granted by the equipment:

- [Jhannyl's Gloves](../../equipment/handwear/jhannyls-gloves.md)

Used by creatures:

- [Isobel](../../creatures/isobel.md)

## Notes

- Despite the description, this passive protects from every condition in [Diseased](../../conditions/technical/diseased-status-group.md), [Poisoned](../../conditions/technical/poisoned-status-group.md), [Paralyzed](../../conditions/technical/paralyzed-status-group.md), and [Blinded](../../conditions/technical/blinded-status-group.md) condition groups, plus [Bloodless](../../conditions/bloodless.md).
- Prior to Patch 8, this passive had a once-per-long-rest limit, but it was removed and can now trigger an unlimited number of times.
- Although Jhannyl's Gloves are associated with [Isobel](../../creatures/isobel.md) (and equipped by her in certain Act Two encounters) the passive from these gloves is hardcoded to function only for player characters, recruited [companions](../../characters/companions.md), and [hirelings](../../core-rules/hirelings.md). Therefore Isobel cannot make use of this passive's benefits.

## Bugs

- This passive emulates [Lesser Restoration](../../spells/level-2/lesser-restoration.md) spell effects without actually casting it, which would trigger effects like [Tempestuous Magic: Flight](../actions/tempestuous-magic-flight.md) or restore [Arcane Ward](arcane-ward.md) charges.
