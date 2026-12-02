---
id: metamagic-twinned-spell
title_en: 'Metamagic: Twinned Spell'
section: features/passive
source_url: https://bg3.wiki/wiki/Metamagic:_Twinned_Spell
source_revision: 432852
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
- Toggleable passive features
- Metamagic
uids:
- Metamagic_Twinned
properties:
  _: Toggleable
---

# Metamagic: Twinned Spell

**Metamagic: Twinned Spell** is a toggleable passive feature used by [Sorcerers](../../classes/sorcerer.md). This ability allows Sorcerers to target two creatures with certain [Spells](../../spells/spells.md).

## Description

Spells that only target 1 creature can target an additional creature.

Costs 1 [Sorcery Point](../../core-rules/sorcery-point.md) per [Spell Slot](../../classes/sorcerer.md) level used. [Cantrips](../../spells/spells.md) also cost 1 [Sorcery Point](../../core-rules/sorcery-point.md).

For spells that don't shoot a projectile, the targets need to be close enough together.

## Properties

- **Details**

- Toggleable

## Technical details

UID

`Metamagic_Twinned`

Property flags: IsToggled, MetaMagic, ToggledDefaultAddToHotbar

Enabled context: `OnActionResourcesChanged`, `OnCastResolved`, `OnLongRest`

Toggle off context: `OnCastResolved`

## How to learn

Classes:

- Class level 2: [Sorcerer](../../classes/sorcerer.md)

Used by creatures:

- [Mizora](../../creatures/mizora.md)

## Notes

- When twin casting a spell, two separate targets must be chosen. The same creature cannot be targeted twice by the same twinned spell.
- This passive can be used with [Drakethroat Glaive](../../equipment/weapons/drakethroat-glaive.md) to enchant two weapons (requires 3 [Sorcery Points](../../core-rules/sorcery-point.md)).
- The following spells cannot be twinned:
  - [Chain Lightning](../../spells/level-6/chain-lightning.md). However, this restriction does not apply to the version of Chain Lightning granted by [Markoheshkir](../../equipment/weapons/markoheshkir.md).
  - Summoning spells.
  - Spells that are able to target multiple creatures, even if those spells are only used to target one creature. This includes spells such as [Magic Missile](../../spells/level-1/magic-missile.md) and [Eldritch Blast](../../spells/level-0/eldritch-blast.md) (after 5th level).
  - Spells that affect an area. This includes spells like [Ice Knife](../../spells/level-1/ice-knife.md) which are single target but with an additional area of effect. The only exceptions are [Hail of Thorns](../../spells/level-1/hail-of-thorns.md) and [Lightning Arrow](../../spells/level-3/lightning-arrow.md).
  - A spell that targets the caster themselves, even if it only affects the caster.

## Bugs

- Due to the lack of a `TargetRadius` check for projectile spells, Twinned Spell is compatible with the *ranged* version of certain spells while also being incompatible with the *melee* version. An example of this is [Ensnaring Strike](../../spells/level-1/ensnaring-strike.md).

## Brief preview

Can use [sorcery points](https://bg3.wiki/wiki/Sorcery_points) to target multiple creatures with spells normally targeting one.
