---
id: necrotic-aura
title_en: Necrotic Aura
section: conditions
source_url: https://bg3.wiki/wiki/Necrotic_Aura
source_revision: 444105
source_lastmod: '2026-11-28T13:56:14Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- Has stack priority
- Has status properties
- Bugs
- Conditions
uids:
- ORI_GALE_NECROTICAURA
- RESURRECTING
---

# Necrotic Aura

**Necrotic Aura**

- Gale exudes Necrotic energy. Nearby creatures take 1d4 [Necrotic](../core-rules/damage-types/necrotic.md) every turn.

## Technical details

UID

`ORI_GALE_NECROTICAURA`

[Stack ID](../core-rules/conditions.md): `RESURRECTING`

[Stack priority](../core-rules/conditions.md): 1

[More properties](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## Condition: Necrosis

**[Necrosis](necrosis.md)**

Radius: 4 m (13 ft)

- Gale exudes Necrotic energy. Creature takes 1~4 [Necrotic](../core-rules/damage-types/necrotic.md) damage every turn.

## Sources of Necrotic Aura

- [Gale](../creatures/gale.md) has this condition when [Dead](dead.md)

## Bugs

- If Gale is revived from a [Downed](downed.md) state (not Dead) by [Revivify](../spells/level-3/revivify.md), [Scroll of Revivify](../items/consumables/scroll-of-revivify.md), or [Scroll of True Resurrection](../items/consumables/scroll-of-true-resurrection.md) he receives Necrotic Aura at the start of his next turn in combat (or after 6 seconds when out of combat) despite being alive due to a possibly miscoded script. See `GLO_Origin_Gale_Death`
