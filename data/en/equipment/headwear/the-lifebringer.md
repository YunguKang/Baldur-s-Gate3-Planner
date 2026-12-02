---
id: the-lifebringer
title_en: The Lifebringer
section: equipment/headwear
source_url: https://bg3.wiki/wiki/The_Lifebringer
source_revision: 432476
source_lastmod: '2026-11-25T16:26:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Helmets
- Uncommon items
- Sparkstruck set
- Self-Heal set
uids:
- MAG_ChargedLightning_TempHP_Circlet
- 3ccc28a3-faa5-4664-a46a-39300b2d3803
- MAG_ChargedLightning_TempHP_Helmet
properties:
  _: Consumable by Gale
---

# The Lifebringer

The Lifebringer is an uncommon circlet which grants the wearer [temporary hit points](https://bg3.wiki/wiki/Hit_Points) whenever they gain [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges).

'Lightning is like magic,' [Yrre](https://bg3.wiki/wiki/Yrre) the Sparkstruck once said. 'And what is [magic](https://bg3.wiki/wiki/Weave) but life itself?'

## Properties

- [Helmets](https://bg3.wiki/wiki/Helmets)
- Rarity: Uncommon

- [Consumable](https://bg3.wiki/wiki/List_of_Items_consumable_by_Gale) by [Gale](https://bg3.wiki/wiki/Gale)

- Weight: 0.5 kg (1 lb)
- Price: 90 gp
- UID `MAG_ChargedLightning_TempHP_Circlet` UUID `3ccc28a3-faa5-4664-a46a-39300b2d3803` Stats `MAG_ChargedLightning_TempHP_Helmet`

### Special

The wearer of this item gains:

- **[Lifecharger](https://bg3.wiki/wiki/Lifecharger)**: When the wearer gains [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges_(condition)), they also gain 3 [Temporary Hit Points](https://bg3.wiki/wiki/Temporary_Hit_Points). The temporary hit points disappear if the wearer runs out of Lightning Charges.

## Where to find

- [Ebonlake Grotto](https://bg3.wiki/wiki/Ebonlake_Grotto) X: 111 Y: -89: Sold by [Blurg](https://bg3.wiki/wiki/Blurg)

## Bugs

*Bugs included from [Lifecharger](https://bg3.wiki/wiki/Lifecharger):*

- Despite the tooltip warning, the condition which grants the temporary hit points does not use the "TEMPORARY_HP" `StackId` and thus may be active on a character in addition to other sources of temporary hit points. In this case, the character will receive the temporary hit points from the highest source, while any lower sources will be used to replenish any lost temporary hit points from the highest source.
