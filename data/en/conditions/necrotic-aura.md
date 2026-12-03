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

- Gale exudes Necrotic energy. Nearby creatures take 1d4 [Necrotic](https://bg3.wiki/wiki/Necrotic) every turn.

## Technical details

UID

`ORI_GALE_NECROTICAURA`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `RESURRECTING`

[Stack priority](https://bg3.wiki/wiki/Stack_priority): 1

[More properties](https://bg3.wiki/wiki/Status_properties): [ApplyToDead](https://bg3.wiki/wiki/Status_properties/ApplyToDead), [BringIntoCombat](https://bg3.wiki/wiki/Status_properties/BringIntoCombat), [InitiateCombat](https://bg3.wiki/wiki/Status_properties/InitiateCombat)

## Condition: Necrosis

**[Necrosis](https://bg3.wiki/wiki/Necrosis)**

Radius: 4 m (13 ft)

- Gale exudes Necrotic energy. Creature takes 1~4 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage every turn.

## Sources of Necrotic Aura

- [Gale](https://bg3.wiki/wiki/Gale) has this condition when [Dead](https://bg3.wiki/wiki/Dead)

## Bugs

- If Gale is revived from a [Downed](https://bg3.wiki/wiki/Downed) state (not Dead) by [Revivify](https://bg3.wiki/wiki/Revivify), [Scroll of Revivify](https://bg3.wiki/wiki/Scroll_of_Revivify), or [Scroll of True Resurrection](https://bg3.wiki/wiki/Scroll_of_True_Resurrection) he receives Necrotic Aura at the start of his next turn in combat (or after 6 seconds when out of combat) despite being alive due to a possibly miscoded script. See `GLO_Origin_Gale_Death`
