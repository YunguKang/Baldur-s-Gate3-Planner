---
id: disintegrating-corpse
title_en: Disintegrating Corpse
section: conditions
source_url: https://bg3.wiki/wiki/Disintegrating_Corpse
source_revision: 442675
source_lastmod: '2026-11-28T13:56:05Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Conditions without sources
- Has status properties
- Conditions
uids:
- CORPSE_SWITCH
---

# Disintegrating Corpse

**Disintegrating Corpse**

This corpse is not long for this world.

- The affected entity's corpse disintegrates into a pile of ash upon death.

## Technical details

[Stack ID](../core-rules/conditions.md): `CORPSE_SWITCH`

[More properties](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [IgnoreResting](technical/status-properties-ignoreresting.md)

## Notes

- Affects certain enemies, often those that are otherworldly or originate from outside the Prime Material Plane. Includes:
  - [Merregon Legionnaire](../creatures/merregon-legionnaire.md)
  - [Hellsboar (creature)](../creatures/hellsboar-creature.md)
  - [Wraiths](../races/wraith.md) including [Mummy](../races/mummy.md) and [Daddy](../creatures/daddy.md).
  - [Poltergeist](../creatures/poltergeist.md)
  - [Myrmidon](../creatures/myrmidon.md)
- Prevents the use of affected entity's corpse for spells like [Animate Dead](../spells/level-3/animate-dead.md). Does not affect the loot dropped.
- Though it has a timed countdown beginning at 2 turns, the countdown will proceed in real-time regardless of Turn-Based Mode being active.
