---
id: thunderbolt-strike
title_en: Thunderbolt Strike
section: features/passive
source_url: https://bg3.wiki/wiki/Thunderbolt_Strike
source_revision: 433350
source_lastmod: '2026-11-28T13:22:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- ThunderboltStrike
---

# Thunderbolt Strike

**Thunderbolt Strike** is a [Tempest Domain](../../classes/subclasses/tempest-domain.md) cleric passive feature that pushes [Large](https://bg3.wiki/wiki/Creature_Size) or smaller creatures 3 m (10 ft) that are dealt [Thunder](../../core-rules/damage-types/thunder.md) or [Lightning](../../core-rules/damage-types/lightning.md) damage from the cleric.

## Description

When you deal [Thunder](../../core-rules/damage-types/thunder.md) or [Lightning](../../core-rules/damage-types/lightning.md) damage to a creature that is [Large](https://bg3.wiki/wiki/Creature_Size) or smaller, you can also push it up to 3 m (10 ft).

## Technical details

UID

`ThunderboltStrike`

Property flags: Highlighted

Stats functor context: `OnDamage`

## How to learn

Classes:

- Class level 6: [Tempest Domain](../../classes/subclasses/tempest-domain.md)

## Bugs

- Creatures pushed off of ledges by this feature do not suffer [fall damage](https://bg3.wiki/wiki/Fall_damage) unless the triggering action has an innate push effect like [Thunderwave](../../spells/level-1/thunderwave.md).
- The push from this feature does not combine with any push from the triggering action itself. In fact, Thunderbolt Strike may even *reduce* the push distance since its push effect takes priority. For example, [Thunderwave](../../spells/level-1/thunderwave.md) normally pushes targets 8 m (27 ft), but this feature reduces this distance to 3 m (10 ft).
- A hidden technical condition, which is responsible for applying a visual effect to struck targets, triggers the passives from [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md), [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md), and [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md).
