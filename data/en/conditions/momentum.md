---
id: momentum
title_en: Momentum
section: conditions
source_url: https://bg3.wiki/wiki/Momentum
source_revision: 447078
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack priority (temp)
- Has tick type
- Has stack type
- Has status properties
- Bugs
- Conditions
uids:
- MAG_MOMENTUM
- MAG_MOMENTUM
---

# Momentum

**Momentum**

- Spurred on by a sense of urgency. [Movement Speed](../core-rules/resources.md) increased by 1.5 m (5 ft) per remaining duration of this effect.
- Removed when [Restrained](restrained.md), [Incapacitated](technical/incapacitated-status-group.md), [Prone](technical/prone-status-group.md), or slowed down.
- **Momentum** has a maximum Duration: 5 turns.

## Technical details

UID

`MAG_MOMENTUM`

[Stack ID](../core-rules/conditions.md): `MAG_MOMENTUM`

[Loses duration](../core-rules/conditions.md): end of turn

[If already applied](../core-rules/conditions.md): add to duration

[More properties](../core-rules/conditions.md): [MultiplyEffectsByDuration](technical/status-properties-multiplyeffectsbyduration.md)

## Notes

- The [Early Access](../meta/early-access.md) item [Chain of Liberation](../equipment/armour/chain-of-liberation.md) interacted with Momentum: once per turn, the wearer could reduce the duration of their Momentum by 1 turn to Sprint, rushing forward in a straight 6 m (20 ft). line that did not provoke [Opportunity Attacks](../features/passive/opportunity-attack.md).

## Bugs

- Due to miscoded `StatusHasStatusGroup()` checks, no conditions besides [Slowed](slowed.md) prematurely removes Momentum.

## Sources of Momentum

- [Boots of Elemental Momentum](../equipment/footwear/boots-of-elemental-momentum.md)
- [Boots of Striding](../equipment/footwear/boots-of-striding.md)
- [Gibus of the Worshipful Servant](../equipment/headwear/gibus-of-the-worshipful-servant.md)
- [Haste Helm](../equipment/headwear/haste-helm.md)
- [Speedy Reply](../equipment/weapons/speedy-reply.md)
- [Springstep Boots](../equipment/footwear/springstep-boots.md)
- [Spurred Band](../equipment/rings/spurred-band.md)
- [Elemental Momentum](../features/passive/elemental-momentum.md)
- [Focused Stride](../features/passive/focused-stride.md)
- [Frantic Urgency](../features/passive/frantic-urgency.md)
- [Lickspittle's Alertness](../features/passive/lickspittles-alertness.md)
- [Nimble Attack](../features/passive/nimble-attack.md)
- [Smooth Start](../features/passive/smooth-start.md)
- [Swift Strides](../features/passive/swift-strides.md)
