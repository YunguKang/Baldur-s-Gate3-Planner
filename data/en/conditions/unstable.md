---
id: unstable
title_en: Unstable
section: conditions
source_url: https://bg3.wiki/wiki/Unstable
source_revision: 445615
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has stack type
- Conditions
uids:
- GREMISHKA_UNSTABLE
- GREMISHKA_UNSTABLE
---

# Unstable

**Unstable**

- The Gremishka is reacting to nearby magic and has become unstable. At the start of its next turn, it will trigger a random effect.

## Technical details

UID

`GREMISHKA_UNSTABLE`

[Stack ID](../core-rules/conditions.md): `GREMISHKA_UNSTABLE`

[If already applied](../core-rules/conditions.md): do not apply

## Notes

- At the start of the Gremishka's next turn, one of the granted *Magic Allergy* actions triggers at random:

| Effect | Weight | Duration | Description |
|---|---|---|---|
| [Chaotic Offence](../features/actions/magic-allergy-chaotic-offence.md) | 3/20 | 3 | Gain 3 [Mirror Images](mirror-image-condition.md), become [Enlarged](enlarged.md), and become [Hastened](hastened-condition.md) all at once. |
| [Force explosion](../features/actions/magic-allergy-force-explosion.md) | 8/20 | 2 | Create an explosion that deals 3d6 [Force](../core-rules/damage-types/force.md) and [Dazes](dazed.md) nearby creatures. |
| [Gremishka Spawn](../features/actions/magic-allergy-gremishka-spawn.md) | 3/20 | Permanent | Burst into pieces. Two new gremishkas are born from your remains. |
| [Ice Bloom](../features/actions/magic-allergy-ice-bloom.md) | 3/20 | 3 | Create a 3 m (10 ft) radius ice surface and gain [Armour of Agathys](armour-of-agathys-condition.md). |
| [Panther Polymorph](../features/actions/magic-allergy-panther-polymorph.md) | 3/20 | Permanent | Turn into a [Panther](../creatures/panther.md). |

## Sources of Unstable

- [Magic Allergy](magic-allergy-condition.md)
