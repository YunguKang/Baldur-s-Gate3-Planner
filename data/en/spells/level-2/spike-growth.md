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

**Spike Growth** is a [level 2 transmutation spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to transform an area of land into a hazardous spiky terrain. Creatures walking through the area have their speed halved and take Piercing damage.

## Description

Shape a piece of ground into hard spikes. A creature walking on the spikes takes 2d4 [Piercing](https://bg3.wiki/wiki/Piercing) damage for every 1.5 m (5 ft) it moves.

The spikes are [Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain), halving a creature's [Movement Speed](https://bg3.wiki/wiki/Movement_Speed).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 2~8**: 2d4 [Piercing](https://bg3.wiki/wiki/Piercing) (Per 1.5 m (5 ft) moved)
- **Details**
  - Range: 18 m (60 ft)
  - Creates Area: Spikes
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_SpikeGrowth`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Spikes

**[Spikes](https://bg3.wiki/wiki/Spikes)**Duration: 100 turnsAoE: 6 m (20 ft) Radius Deals 2d4 [Piercing](https://bg3.wiki/wiki/Piercing) damage every time a creature moves on top of the spikes. Type: [Surface](https://bg3.wiki/wiki/Area#Surface) Condition: Spike Growth **[Spike Growth](https://bg3.wiki/wiki/Spike_Growth_(condition))**Duration: Whilst on surface • Take 2d4 [Piercing](https://bg3.wiki/wiki/Piercing) for every 1.5 m (5 ft) moved on the spikes. Condition: Difficult Terrain **[Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain)**Duration: Whilst on surface • [Movement Speed](https://bg3.wiki/wiki/Movement_Speed) halved

## How to learn

Classes:

- Class level 3: [Druid](https://bg3.wiki/wiki/Druid), [Nature Domain](https://bg3.wiki/wiki/Nature_Domain) (Domain Spell), and [Circle of the Land](https://bg3.wiki/wiki/Circle_of_the_Land) (Arctic or Mountain)
- Class level 5: [Ranger](https://bg3.wiki/wiki/Ranger)
- Class level 6: [College of Lore](https://bg3.wiki/wiki/College_of_Lore) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

Other ways to learn:

- There are no scrolls available for [wizards](https://bg3.wiki/wiki/Wizard) to [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) to their spellbooks. [Scroll of Spike Growth](https://bg3.wiki/wiki/Scroll_of_Spike_Growth) has been entirely removed from the game.

## Notes

- This spell requires [Concentration](https://bg3.wiki/wiki/Concentration); casting other [concentration spell](https://bg3.wiki/wiki/Concentration#Concentration_Spells) like [Hunter's Mark](https://bg3.wiki/wiki/Hunter%27s_Mark) will remove the surface.
- Damage from this spell is negated by [Land's Stride: Plants](https://bg3.wiki/wiki/Land%27s_Stride:_Plants). Circle of the Land druids, Wildheart barbarians, and rangers are able to navigate Spike Growth completely unimpeded once they acquire this hidden feature at levels 6 and 8 respectively.
  - Other forms of [Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain) immunity such as [Freedom of Movement](https://bg3.wiki/wiki/Freedom_of_Movement), while allowing full movement, do not prevent damage while traversing this spell's area.

## Bugs

- The level 4 version of this spell incorrectly uses a level 3 spell slot.
