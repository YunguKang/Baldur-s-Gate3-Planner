---
id: ring-of-elemental-infusion
title_en: Ring of Elemental Infusion
section: equipment/rings
source_url: https://bg3.wiki/wiki/Ring_of_Elemental_Infusion
source_revision: 422375
source_lastmod: '2026-11-16T18:34:10Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Rings
- Uncommon items
- Sources of Fire damage
- Sources of Lightning damage
- Sources of Cold damage
- Sources of Thunder damage
- Sources of Acid damage
- Elemental set
- Gish (hybrid) set
uids:
- MAG_ElementalGish_ElementalInfusion_Ring
- 9ce563ca-82b0-4c28-bd82-8640fd0a5be3
- MAG_ElementalGish_ElementalInfusion_Ring
---

# Ring of Elemental Infusion

The Ring of Elemental Infusion is an uncommon [Ring](https://bg3.wiki/wiki/Rings) that infuses your weapon with the element of your spells or cantrips, dealing additional damage.

The mysterious gem set in this ring seems to change hues whenever you aren't looking.

## Properties

- [Rings](https://bg3.wiki/wiki/Rings)
- Rarity: Uncommon
- Weight: 0.05 kg (0.1 lb)
- Price: 40 gp
- UID `MAG_ElementalGish_ElementalInfusion_Ring` UUID `9ce563ca-82b0-4c28-bd82-8640fd0a5be3` Stats `MAG_ElementalGish_ElementalInfusion_Ring`

### Special

The wearer of this item gains:

- **[Elemental Infusion](https://bg3.wiki/wiki/Elemental_Infusion)**: When you deal [Acid](https://bg3.wiki/wiki/Acid), [Cold](https://bg3.wiki/wiki/Cold), [Fire](https://bg3.wiki/wiki/Fire), [Lightning](https://bg3.wiki/wiki/Lightning), or [Thunder](https://bg3.wiki/wiki/Thunder) damage using a [Spell](https://bg3.wiki/wiki/Spell) or a [Cantrip](https://bg3.wiki/wiki/Cantrip), that element infuses your weapon. Until the end of your next turn, you deal an additional **1d4** damage of that element on your first successful weapon attack.

## Where to find

- [Crèche Y'llek](https://bg3.wiki/wiki/Cr%C3%A8che_Y%27llek) X: 1303 Y: -798: Worn by [Gish Umr'a'ac](https://bg3.wiki/wiki/Umr%27a%27ac) in the southern section of the Infirmary

## Notes

*Notes included from [Elemental Infusion](https://bg3.wiki/wiki/Elemental_Infusion):*

- Elemental Infusion can apply its damage bonus [multiple times](https://bg3.wiki/wiki/Damage_rider_as_source) to a single weapon attack.
- The individual elemental damage boost conditions all share the same `StackID` with each other, meaning only one may be active on a character at a time. However, the conditions also use a `StackType` of `Overwrite`, meaning the last condition applied from the passive is the condition that will actually affect the wearer's next weapon attack. Due to the way the passive is written, this causes a priority effect where the conditions follow this order of priority (with the later conditions overwriting the earlier conditions):
  - [Acid Infusion](https://bg3.wiki/wiki/Acid_Infusion_(condition)) < [Cold Infusion](https://bg3.wiki/wiki/Cold_Infusion_(condition)) < [Fire Infusion](https://bg3.wiki/wiki/Fire_Infusion_(condition)) < [Lightning Infusion](https://bg3.wiki/wiki/Lightning_Infusion_(condition)) < [Thunder Infusion](https://bg3.wiki/wiki/Thunder_Infusion_(condition))
    - This means that if a character attacks an enemy with a spell that deals primarily Fire damage, but is also dealing bonus Thunder damage, the character will be left with Thunder Infusion.
