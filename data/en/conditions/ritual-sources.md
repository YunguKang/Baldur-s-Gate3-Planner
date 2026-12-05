---
id: ritual-sources
title_en: Ritual Sources
section: conditions
source_url: https://bg3.wiki/wiki/Ritual_Sources
source_revision: 445234
source_lastmod: '2026-11-28T13:56:24Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups
- Has tick type
- Has stack type
- Has stack priority
- No status properties
- Conditions with shared stack IDs
- Conditions
uids:
- LOW_CAZADORSPALACE_SPAWNBUFF_001
- LOW_CAZADORSPALACE_SPAWNBUFFS
---

# Ritual Sources

**Ritual Sources**

- For each ritual source, your movement increases by 1 m (3 ft), you receive 10 [temporary hit points](../core-rules/hit-points.md) and your attacks and spells deal an additional 1d10 [Necrotic](../core-rules/damage-types/necrotic.md) damage, after draining a vampire spawn's life force.

## Technical details

UID

`LOW_CAZADORSPALACE_SPAWNBUFF_001`

[Stack ID](../core-rules/conditions.md): `LOW_CAZADORSPALACE_SPAWNBUFFS`

[Loses duration](../core-rules/conditions.md): start of turn

[If already applied](../core-rules/conditions.md): replace current

[Stack priority](../core-rules/conditions.md): 1

## Sources of Ritual Sources

- Each party member or allied summon[*verify*] can occupy a ritual circle to gain one stack of this condition.
- Cazador gains the effect of all active ritual circles not blocked by the party, up to a buff of 7 m (23 ft) to [Movement Speed](../core-rules/resources.md), 70 [temporary hit points](../core-rules/hit-points.md), and 7d10 [Necrotic](../core-rules/damage-types/necrotic.md) damage.

## Notes

- Killing a spawn permanently disables their ritual circle.
  - Freeing Astarion with the [Help](../features/actions/help.md) action disables his ritual circle unless recaptured by Cazador.
- The temporary hit points can be refreshed by stepping off a circle and back onto it.
- The ritual circles in front of three of the spawn provide additional buffs:
  - [Astarion](../creatures/astarion.md) – [Ritual Drain: Astarion](ritual-drain-astarion.md)
  - [Violet](../creatures/violet.md) – [Ritual Drain: Violet](ritual-drain-violet.md)
  - [Yousen](../creatures/yousen.md) – [Ritual Drain: Yousen](ritual-drain-yousen.md)
- As noted in the status properties, this condition does not stack. Instead there is a unique condition associated with each possible number of sources:
  - `LOW_CAZADORSPALACE_SPAWNBUFF_001`
  - `LOW_CAZADORSPALACE_SPAWNBUFF_002`
  - `LOW_CAZADORSPALACE_SPAWNBUFF_003`
  - `LOW_CAZADORSPALACE_SPAWNBUFF_004`
  - `LOW_CAZADORSPALACE_SPAWNBUFF_005`
  - `LOW_CAZADORSPALACE_SPAWNBUFF_006`
  - `LOW_CAZADORSPALACE_SPAWNBUFF_007`

## Creatures with Ritual Sources

- [Cazador Szarr](../creatures/cazador-szarr.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `LOW_CAZADORSPALACE_SPAWNBUFFS`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Ritual Sources | • For each ritual source, your movement increases by 1 m (3 ft), you receive 10 [temporary hit points](../core-rules/hit-points.md) and your attacks and spells deal an additional 1d10 [Necrotic](../core-rules/damage-types/necrotic.md) damage, after draining a vampire spawn's life force. |
| [Sinister Lord](sinister-lord.md) | • With the ritual complete Cazador has ascended. His [movement speed](../core-rules/resources.md) is permanently increased by 7 m (23 ft), his [Armour Class](../core-rules/armour-class.md) by 5, the damage of his attacks and spells increases by 7d10 [Necrotic](../core-rules/damage-types/necrotic.md), and he regains 100 [Hit Points](../core-rules/hit-points.md) per turn. |

## Brief preview

For each ritual source, gains +1 m (3 ft) [movement](https://bg3.wiki/wiki/Movement), +10 temporary [HP](https://bg3.wiki/wiki/HP), and +1d10 [necrotic](../core-rules/damage-types/necrotic.md) damage on attacks and spells.
