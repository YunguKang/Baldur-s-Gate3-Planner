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

When the wearer becomes [Blinded](https://bg3.wiki/wiki/Blinded), [Paralysed](https://bg3.wiki/wiki/Paralysed) or [Poisoned](https://bg3.wiki/wiki/Poisoned), they automatically cast [Lesser Restoration](https://bg3.wiki/wiki/Lesser_Restoration) on themselves.

## Technical details

UID

`MAG_Harpers_JhannylGloves_Passive`

Stats functor context: `OnStatusApplied`

## Condition: Reactive Restoration

**[Reactive Restoration](https://bg3.wiki/wiki/Reactive_Restoration)**

- When [Blinded](https://bg3.wiki/wiki/Blinded), [Paralysed](https://bg3.wiki/wiki/Paralysed), or [Poisoned](https://bg3.wiki/wiki/Poisoned), the affected entity is automatically [Restored](https://bg3.wiki/wiki/Lesser_Restoration).

## How to learn

Granted by the equipment:

- [Jhannyl's Gloves](https://bg3.wiki/wiki/Jhannyl%27s_Gloves)

Used by creatures:

- [Isobel](https://bg3.wiki/wiki/Isobel)

## Notes

- Despite the description, this passive protects from every condition in [Diseased](https://bg3.wiki/wiki/Diseased_(status_group)), [Poisoned](https://bg3.wiki/wiki/Poisoned_(status_group)), [Paralyzed](https://bg3.wiki/wiki/Paralyzed_(status_group)), and [Blinded](https://bg3.wiki/wiki/Blinded_(status_group)) condition groups, plus [Bloodless](https://bg3.wiki/wiki/Bloodless).
- Prior to Patch 8, this passive had a once-per-long-rest limit, but it was removed and can now trigger an unlimited number of times.
- Although Jhannyl's Gloves are associated with [Isobel](https://bg3.wiki/wiki/Isobel) (and equipped by her in certain Act Two encounters) the passive from these gloves is hardcoded to function only for player characters, recruited [companions](https://bg3.wiki/wiki/Companions), and [hirelings](https://bg3.wiki/wiki/Hirelings). Therefore Isobel cannot make use of this passive's benefits.

## Bugs

- This passive emulates [Lesser Restoration](https://bg3.wiki/wiki/Lesser_Restoration) spell effects without actually casting it, which would trigger effects like [Tempestuous Magic: Flight](https://bg3.wiki/wiki/Tempestuous_Magic:_Flight) or restore [Arcane Ward](https://bg3.wiki/wiki/Arcane_Ward) charges.
