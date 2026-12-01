---
id: castigated-by-divinity
title_en: Castigated By Divinity
section: conditions
source_url: https://bg3.wiki/wiki/Castigated_By_Divinity
source_revision: 442342
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Legacy condition section
- Has status groups
- Has tick type
- Has status properties
- Conditions
uids:
- LOW_STORMSHORETABERNACLE_GODCURSED
- LOW_STORMSHORETABERNACLE_GODCURSED
---

# Castigated By Divinity

**Castigated By Divinity**

- Affected entity is cursed by transgressed and irritable gods. When it falls unconscious, it immediately dies. Moreover, when it dies, a terrible envoy of the offended deity is conjured from the entity's corpse.

[Cursed](../unsorted/cursed-status-group.md)

## Technical details

UID

`LOW_STORMSHORETABERNACLE_GODCURSED`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `LOW_STORMSHORETABERNACLE_GODCURSED`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Cursed](https://bg3.wiki/wiki/SG_Cursed)

[Loses duration](../core-rules/conditions.md): N/A

[More properties](https://bg3.wiki/wiki/Status_properties): [ApplyToDead](https://bg3.wiki/wiki/Status_properties/ApplyToDead), [IgnoreResting](https://bg3.wiki/wiki/Status_properties/IgnoreResting)

## Sources of Castigated By Divinity

- Looting any item from the offering chests[1] in the [Stormshore Tabernacle](https://bg3.wiki/wiki/Stormshore_Tabernacle) basement
- Killing [Vicar Humbletoes](https://bg3.wiki/wiki/Humbletoes)

## Notes

- This condition replaces [Anointed in Splendour](https://bg3.wiki/wiki/Anointed_in_Splendour) if the character has received it, though it can always be reapplied later.
- Only transferring an item directly from a chest to the inventory of an active party member inflicts this condition.[2]
- The *"terrible envoy of the offended deity"* is a [Deva](https://bg3.wiki/wiki/Deva), [Djinni](https://bg3.wiki/wiki/Djinni), or [Cambion](https://bg3.wiki/wiki/Cambion_(creature)) depending on the afflicted character:
  - For non-[Clerics](../classes/cleric.md), the enemy is a Deva.[3]
  - For clerics, the type of enemy is dependent on the [deity](../lore/deities.md) they worship:
    - Good Deities[4] – **Devas**
    - Neutral Deities[5] –**Djinn**
    - Evil Deities[6] –**Cambions**
- If the afflicted character dies or is cured via [Remove Curse](https://bg3.wiki/wiki/Remove_Curse) or [Greater Restoration](https://bg3.wiki/wiki/Greater_Restoration), one enemy is spawned; if they are healed, [short rest](https://bg3.wiki/wiki/Short_rest), [long rest](https://bg3.wiki/wiki/Long_rest), or die, two enemies are spawned.[*verify*]
- Nearby characters may become hostile to the summoned enemies, making them temporary allies of the party.[7] XP is still gained for any of the summons killed, and the party receives no penalty for NPC allies killed in this manner.

## Footnotes and references

1. ↑ The curse is tied to the chest, not the items. Any item can be moved from the party's inventory to a chest and back to trigger it.
2. ↑ Items can safely be sent to the inventory of a companion not in the active party or picked up off the ground after dragging them there or destroying the chest.
3. ↑ Prior to patching, spawning a Deva with this curse used to be a common way to acquire the powerful [Deva Mace](https://bg3.wiki/wiki/Deva_Mace) they carry.
4. ↑ Bahamut, Corellon Larethian, Eilistraee, Garl Glittergold, Ilmater, Lathander, Mielikki, Moradin, Mystra, Selûne, Shar (if [Nightsong](../creatures/aylin.md) is freed, and the only non-good deity in this list), Tymora, Tyr, and Yondalla
5. ↑ Tempus, Helm, Kelemvor, and Oghma
6. ↑ Gruumsh, Laduguer, Lolth, Shar (if Nightsong is killed), Tiamat, Talos, and Vlaakith
7. ↑ This includes members of the Flaming Fist and their Steel Watchers.
