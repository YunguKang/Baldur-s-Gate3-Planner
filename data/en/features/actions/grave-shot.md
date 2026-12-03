---
id: grave-shot
title_en: Grave Shot
section: features/actions
source_url: https://bg3.wiki/wiki/Grave_Shot
source_revision: 402414
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Ranged weapon attacks
- Actions
- Sources of Necrotic damage
uids:
- Projectile_LOW_Houndmaster_GraveShot
- Projectile_LOW_Houndmaster_GraveShot_1
- Projectile_LOW_Houndmaster_GraveShot_2
- Projectile_LOW_Houndmaster_GraveShot_3
- Projectile_LOW_Houndmaster_GraveShot_4
- Projectile_LOW_Houndmaster_GraveShot_5
- Projectile_LOW_Houndmaster_GraveShot_6
properties:
  Cost: Action
  'Damage: 6~15': 1d10 + 5 Necrotic
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: 18 m (60 ft)'
---

# Grave Shot

**Grave Shot** is a unique weapon action used by [Houndmaster Pol](https://bg3.wiki/wiki/Houndmaster_Pol). It fires a bolt of necrotic damage which can be significantly strengthened by consuming up to 6 [Predator Essences](../../conditions/predator-essence.md).

## Description

Loose a bolt of necrotic energy. You can spend [Predator Essence](../../conditions/predator-essence.md) to empower the shot.

Each Predator Essence adds 4d10 [Necrotic](../../core-rules/damage-types/necrotic.md) and heals you for 4d10 [Hit Points](../../core-rules/hit-points.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~15**: 1d10 + 5 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)

## At higher levels

- With [Predator Essence: 1](../../conditions/predator-essence.md), the attack deals 5d10 + 5 [Necrotic](../../core-rules/damage-types/necrotic.md) and heals 4d10 [Hit Points](../../core-rules/hit-points.md).
- With [Predator Essence: 2](../../conditions/predator-essence.md), the attack deals 9d10 + 5 [Necrotic](../../core-rules/damage-types/necrotic.md) and heals 8d10 [Hit Points](../../core-rules/hit-points.md).
- With [Predator Essence: 3](../../conditions/predator-essence.md), the attack deals 13d10 + 5 [Necrotic](../../core-rules/damage-types/necrotic.md) and heals 12d10 [Hit Points](../../core-rules/hit-points.md).
- With [Predator Essence: 4](../../conditions/predator-essence.md), the attack deals 17d10 + 5 [Necrotic](../../core-rules/damage-types/necrotic.md) and heals 16d10 [Hit Points](../../core-rules/hit-points.md).
- With [Predator Essence: 5](../../conditions/predator-essence.md), the attack deals 21d10 + 5 [Necrotic](../../core-rules/damage-types/necrotic.md) and heals 20d10 [Hit Points](../../core-rules/hit-points.md).
- With [Predator Essence: 6](../../conditions/predator-essence.md), the attack deals 25d10 + 5 [Necrotic](../../core-rules/damage-types/necrotic.md) and heals 24d10 [Hit Points](../../core-rules/hit-points.md).

## Technical details

UIDs

`Projectile_LOW_Houndmaster_GraveShot`

Base version with no Predator Essence

`Projectile_LOW_Houndmaster_GraveShot_1`

Version unlocked with 1 essence

`Projectile_LOW_Houndmaster_GraveShot_2`

Version unlocked with 2 essence

`Projectile_LOW_Houndmaster_GraveShot_3`

Version unlocked with 3 essence

`Projectile_LOW_Houndmaster_GraveShot_4`

Version unlocked with 4 essence

`Projectile_LOW_Houndmaster_GraveShot_5`

Version unlocked with 5 essence

`Projectile_LOW_Houndmaster_GraveShot_6`

Version unlocked with 6 essence

Spell flags

DisplayInItemTooltip, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

Used by creatures: [Houndmaster Pol](https://bg3.wiki/wiki/Houndmaster_Pol)

## Notes

- This attack consumes all collected essences on use.
- While this attack is capable of dealing tremendous damage, it is unlikely that Houndmaster Pol will be able to reach high amounts of [Predator Essence](../../conditions/predator-essence.md). The sequence of events required to gain Predator Essence is:
  - Pol casts [Houndmaster's Mark](houndmasters-mark.md) on target.
  - One of Pol's hounds ([Gordis](../../creatures/gordis.md), [Rocky](../../creatures/rocky.md), or [Zina](../../creatures/zina.md)) lands an attack on the marked creature and gains a [Prey Essence](../../conditions/prey-essence.md).
  - The hound runs back to Pol and uses [Have Nice Gift!](have-nice-gift.md) to turn the Prey Essence into a stack of Predator Essence for Pol.
