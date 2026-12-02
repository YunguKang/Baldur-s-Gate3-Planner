---
id: shadow-blade-ring
title_en: Shadow Blade Ring
section: equipment/rings
source_url: https://bg3.wiki/wiki/Shadow_Blade_Ring
source_revision: 423045
source_lastmod: '2026-11-22T04:27:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Rings
- Uncommon items
- Sources of Psychic damage
- Psychic set
- Relics of Deep Duerra's Rebellious Children
uids:
- MAG_Shadow_ShadowBlade_Ring
- 8cc165d7-0372-4f4b-b4ac-f424f4069af1
- MAG_Shadow_ShadowBlade_Ring
---

# Shadow Blade Ring

Shadow Blade Ring is an uncommon [Ring](https://bg3.wiki/wiki/Rings) that grants its wearer the ability to cast [Shadow Blade](https://bg3.wiki/wiki/Shadow_Blade). It is a reward for completing the quest [Find Arabella's Parents](https://bg3.wiki/wiki/Find_Arabella%27s_Parents).

One of the relics of [Deep Duerra's](https://bg3.wiki/wiki/Deep_Duerra) rebellious children. Long ago in a foreboding realm called Hammergrim, Deep Duerra, daughter of the dour god Laduguer, sired a great many heirs to her twisted corundum throne.

## Properties

- [Rings](https://bg3.wiki/wiki/Rings)
- Rarity: Uncommon
- Weight: 0.05 kg (0.1 lb)
- Price: 105 gp
- UID `MAG_Shadow_ShadowBlade_Ring` UUID `8cc165d7-0372-4f4b-b4ac-f424f4069af1` Stats `MAG_Shadow_ShadowBlade_Ring`

### Special

The wearer of this item gains:

- **[Shadow Blade](https://bg3.wiki/wiki/Shadow_Blade) (Bonus Action)**: Cast as a level 2 spell (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest).)

## Where to find

- [Campsite (Act Two)](https://bg3.wiki/wiki/Campsite_(Act_Two)): Rewarded by [Arabella](https://bg3.wiki/wiki/Arabella) for completing the quest [Find Arabella's Parents](https://bg3.wiki/wiki/Find_Arabella%27s_Parents)

## Notes

As of Patch 8:

- The spell does not require concentration anymore and the conjured blade lasts until long rest.
  - As a result, the ring can produce multiple shadow blades - one per each short rest.
- The ring can be unequipped after summoning the shadow blade.
- The ring's shadow blade can be summoned and equipped in addition to one summoned using spell slots.
- The ring's shadow blade can also be transferred between characters and equipped by anyone in the party, or even dropped on the ground without it de-spawning, meaning that it can have spells and other effects cast upon it, such as [Draconic Elemental Weapon](https://bg3.wiki/wiki/Draconic_Elemental_Weapon) granted by the [Drakethroat Glaive](https://bg3.wiki/wiki/Drakethroat_Glaive).

## Bugs

- Unequipping this ring will break the character's current [Concentration](https://bg3.wiki/wiki/Concentration) spell so long as the shadow blade is currently summoned.
- Due to a miscoded `SummonInInventory` functor:
  - The ring's shadow blade can be:
    - Transferred between characters and equipped by anyone in the party,
    - Dropped on the ground without it de-spawning.
  - Previously conjured blades do not disappear from the caster's inventory upon a new spell casting.
