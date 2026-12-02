---
id: preys-scent-swarmkeeper
title_en: Prey's Scent (Swarmkeeper)
section: features/passive
source_url: https://bg3.wiki/wiki/Prey's_Scent_(Swarmkeeper)
source_revision: 432968
source_lastmod: '2026-11-28T13:27:04Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
- Patch 8 content
uids:
- HuntersMark_Swarmkeeper_Bee
- HuntersMark_Swarmkeeper_Jellyfish
- HuntersMark_Swarmkeeper_Moth
---

# Prey's Scent (Swarmkeeper)

> This article is about the Swarmkeeper passive feature. For the Beastmaster passive feature, see [Prey's Scent](preys-scent.md).

**Prey's Scent** is passive feature available to [Swarmkeepers](../../classes/subclasses/swarmkeeper.md) which lets their swarms benefit from [Hunter's Mark](../../spells/level-1/hunters-mark.md).

## Description

Your swarm deals additional damage to creatures marked by [Hunter's Mark](../../spells/level-1/hunters-mark.md)

## Technical details

UIDs

`HuntersMark_Swarmkeeper_Bee`

`HuntersMark_Swarmkeeper_Jellyfish`

`HuntersMark_Swarmkeeper_Moth`

Property flags: Highlighted

## How to learn

Classes:

- Class level 3: [Swarmkeeper](../../classes/subclasses/swarmkeeper.md)

## Notes

- This effect is only triggered when using the attack ability for the chosen swarm. Other abilities such as [Flurry of Moths: Blinding Swarm](https://bg3.wiki/wiki/Flurry_of_Moths:_Blinding_Swarm) *will not* deal damage from Prey's Scent.
- The damage type depends on the Gathered Swarm type and matches the damage that it normally deals.
  - Legion of Bees: Attack gets 1d6 [Piercing](../../core-rules/damage-types/piercing.md) bonus damage.
  - Cloud of Jellyfish: Attack gets 1d6 [Lightning](../../core-rules/damage-types/lightning.md) bonus damage.
  - Flurry of Moths: Attack gets 1d6 [Psychic](../../core-rules/damage-types/psychic.md) bonus damage.
- [Mighty Swarm](mighty-swarm.md) increases the damage of these attacks from 1d6 to 1d8, but the bonus damage from Prey's Scent remains 1d6.
- On a [critical hit](../../core-rules/critical-hit.md), the damage of the swarm attack is doubled to 2d6, but Prey's Scent still only deals 1d6 damage.

## Bugs

- This passive is not correctly removed from characters upon respec, and will continue to display permanently in a character's "Notable Features" section even when no longer specced as a Ranger.
