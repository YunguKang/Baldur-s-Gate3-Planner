---
id: arcane-shot-bursting-arrow
title_en: 'Arcane Shot: Bursting Arrow'
section: features/actions
source_url: https://bg3.wiki/wiki/Arcane_Shot:_Bursting_Arrow
source_revision: 416032
source_lastmod: '2026-11-28T13:28:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Ranged weapon attacks
- Actions
- Sources of Force damage
- Bugs
- Patch 8 content
uids:
- Projectile_ArcaneShot_BurstingArrow
properties:
  Cost: Action + Arcane Arrow
  'Damage: 2~12': Normal weapon damage + 2d6 Force
  Details:
  - 'Ranged Weapon Attack Roll (On Miss: Arrow does not explode and Arcane Arrow cost is refunded)'
  - 'Range: Normal weapon range'
  - 'AoE: 5 m (17 ft) Radius'
---

# Arcane Shot: Bursting Arrow

**Arcane Shot: Bursting Arrow** is a special arcane arrow attack available to [Arcane Archers](../../classes/subclasses/arcane-archer.md) which deals 2d6 [Force](../../core-rules/damage-types/force.md) damage in a small radius around the target in addition to normal weapon damage.

## Description

Use Evocation magic to make your arrow explode on impact and deal an additional 2d6 [Force](../../core-rules/damage-types/force.md) damage to targets within 5 m (17 ft).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Arcane Arrow](../other/arcane-arrow.md)
- **Damage: 2~12**: Normal weapon damage+ 2d6 [Force](../../core-rules/damage-types/force.md)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md) (On Miss: Arrow does not explode and Arcane Arrow cost is refunded)
  - Range: Normal weapon range
  - AoE: 5 m (17 ft) Radius

## Technical details

UID

`Projectile_ArcaneShot_BurstingArrow`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

Classes:

- Class level 3: [Arcane Archer](../../classes/subclasses/arcane-archer.md)

## Notes

- There is no saving throw to reduce or avoid the explosion damage so this Arcane Arrow option does not benefit from [Intelligence](../../core-rules/abilities/intelligence.md).

## Bugs

- Unlike most other Arcane Shot options, this action consumes the [Arcane Arrow](../other/arcane-arrow.md) immediately rather than on hit. Instead, this resource cost is refunded on a miss which is almost equivalent behaviour. This results in some unusual behaviour with [Curving Shot](../passive/curving-shot.md). If Bursting Shot misses its initial target, the [Arcane Arrow](../other/arcane-arrow.md) cost is refunded and then the attack is redirected to a new target. If this target is hit, the Bursting Arrow will apply for effectively free. If the redirected hit also misses, it will refund yet another Arcane Arrow netting +1 [Arcane Arrow](../other/arcane-arrow.md) in total.
