---
id: spike-growth
title_en: Spike Growth
section: spells/level-2
source_url: https://bg3.wiki/wiki/Spike_Growth
source_revision: 404076
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Transmutation spells
- Actions
- Sources of Piercing damage
- Bugs
uids:
- Target_SpikeGrowth
properties:
  Cost: Action + Level 2 Spell Slot
  'Damage: 2~8': 2d4 Piercing (Per 1.5 m (5 ft) moved)
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Spikes'
  - Concentration
---

# Spike Growth

**Spike Growth** is a [level 2 transmutation spell](../spells.md). It allows spellcasters to transform an area of land into a hazardous spiky terrain. Creatures walking through the area have their speed halved and take Piercing damage.

## Description

Shape a piece of ground into hard spikes. A creature walking on the spikes takes 2d4 [Piercing](../../core-rules/damage-types/piercing.md) damage for every 1.5 m (5 ft) it moves.

The spikes are [Difficult Terrain](../../conditions/difficult-terrain.md), halving a creature's [Movement Speed](../../core-rules/resources.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Damage: 2~8**: 2d4 [Piercing](../../core-rules/damage-types/piercing.md) (Per 1.5 m (5 ft) moved)
- **Details**
  - Range: 18 m (60 ft)
  - Creates Area: Spikes
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_SpikeGrowth`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Spikes

**[Spikes](https://bg3.wiki/wiki/Spikes)**Duration: 100 turnsAoE: 6 m (20 ft) Radius Deals 2d4 [Piercing](../../core-rules/damage-types/piercing.md) damage every time a creature moves on top of the spikes. Type: [Surface](../../core-rules/areas.md) Condition: Spike Growth **[Spike Growth](https://bg3.wiki/wiki/Spike_Growth_(condition))**Duration: Whilst on surface • Take 2d4 [Piercing](../../core-rules/damage-types/piercing.md) for every 1.5 m (5 ft) moved on the spikes. Condition: Difficult Terrain **[Difficult Terrain](../../conditions/difficult-terrain.md)**Duration: Whilst on surface • [Movement Speed](../../core-rules/resources.md) halved

## How to learn

Classes:

- Class level 3: [Druid](../../classes/druid.md), [Nature Domain](../../classes/subclasses/nature-domain.md) (Domain Spell), and [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Arctic or Mountain)
- Class level 5: [Ranger](../../classes/ranger.md)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks. [Scroll of Spike Growth](https://bg3.wiki/wiki/Scroll_of_Spike_Growth) has been entirely removed from the game.

## Notes

- This spell requires [Concentration](../../core-rules/concentration.md); casting other [concentration spell](../../core-rules/concentration.md) like [Hunter's Mark](../level-1/hunters-mark.md) will remove the surface.
- Damage from this spell is negated by [Land's Stride: Plants](../../features/passive/lands-stride-plants.md). Circle of the Land druids, Wildheart barbarians, and rangers are able to navigate Spike Growth completely unimpeded once they acquire this hidden feature at levels 6 and 8 respectively.
  - Other forms of [Difficult Terrain](../../conditions/difficult-terrain.md) immunity such as [Freedom of Movement](../level-4/freedom-of-movement.md), while allowing full movement, do not prevent damage while traversing this spell's area.

## Bugs

- The level 4 version of this spell incorrectly uses a level 3 spell slot.
