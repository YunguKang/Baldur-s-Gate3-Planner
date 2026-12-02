---
id: tarnished-ring
title_en: Tarnished Ring
section: equipment/rings
source_url: https://bg3.wiki/wiki/Tarnished_Ring
source_revision: 438492
source_lastmod: '2026-11-25T20:32:23Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Rings
- Common items
- Bugs
- Uncommon items
uids:
- S_UND_MushroomHunter_WeddingRing
- 5e309a15-0f33-4343-b0f5-e98ff71219fc
- S_LOW_Giuldhall_Member_005_Ring
- 75a0d606-00de-4324-9bed-091310d643ed
- QUEST_WYR_RestoredMagicRing
- 9030e638-b086-4e0d-aeb9-365b03470679
- QUEST_WYR_RestoredMagicRing
---

# Tarnished Ring

The Tarnished Ring is a common [Ring](../other/rings.md) belonging to [Derryth Bonecloak](../../creatures/derryth-bonecloak.md).

A cheap ring marred by rust and a thin patina of neglect.

## Properties

- [Rings](../other/rings.md)
- Rarity: Common
- Weight: 0.05 kg (0.1 lb)
- Price: 40 gp
- UID `S_UND_MushroomHunter_WeddingRing` UUID `5e309a15-0f33-4343-b0f5-e98ff71219fc`

## Where to find

- Carried by [Derryth Bonecloak](../../creatures/derryth-bonecloak.md)

## Notes

- If the party offer [Noblestalk](../../items/other/noblestalk.md) to [Derryth Bonecloak](../../creatures/derryth-bonecloak.md), she initially claims to have no reward to offer. She can be given it regardless. A DC 10 Intimidation check results in her handing over her wedding ring which is the Tarnished Ring.

# Variant

The Tarnished Ring is a common [Ring](../other/rings.md) belonging to [Doozy the Dunce](https://bg3.wiki/wiki/Doozy_the_Dunce).

A cheap ring marred by rust and a thin patina of neglect.

## Properties

- [Rings](../other/rings.md)
- Rarity: Common
- Weight: 0.05 kg (0.1 lb)
- Price: 40 gp
- UID `S_LOW_Giuldhall_Member_005_Ring` UUID `75a0d606-00de-4324-9bed-091310d643ed`

## Where to find

- In the pit in the [Guildhall](https://bg3.wiki/wiki/Guildhall) at X: -23 Y: 741

## Notes

- This ring can also be looted from [Dairow Vin](https://bg3.wiki/wiki/Dairow_Vin).

# Variant

The Tarnished Ring is an uncommon [Ring](../other/rings.md) created by combining the [Gemless Ring](https://bg3.wiki/wiki/Gemless_Ring) with the [Ringless Gem](https://bg3.wiki/wiki/Ringless_Gem). It can be sold to [Traders](../../core-rules/traders.md) for a bit of gold.

A cheap ring marred by rust and a thin patina of neglect.

## Properties

- [Rings](../other/rings.md)
- Rarity: Uncommon
- Weight: 0.05 kg (0.1 lb)
- Price: 40 gp
- UID `QUEST_WYR_RestoredMagicRing` UUID `9030e638-b086-4e0d-aeb9-365b03470679` Stats `QUEST_WYR_RestoredMagicRing`

## Where to find

- [Rivington](../../locations/rivington.md): Created by [combining](../../core-rules/combining.md):
  - [Gemless Ring](https://bg3.wiki/wiki/Gemless_Ring) - looted from the [Refugee Corpse](https://bg3.wiki/wiki/Garrett) on the cliffs of northeastern [Rivington](../../locations/rivington.md) at X: 46 Y: 66
  - [Ringless Gem](https://bg3.wiki/wiki/Ringless_Gem) - sold by [Ferg Drogher](https://bg3.wiki/wiki/Ferg_Drogher) in the [Rivington](../../locations/rivington.md) refugee camp at X: 45 Y: -98

## Notes

- This item currently serves no purpose other than to be sold to [Traders](../../core-rules/traders.md) for a bit of extra gold.
- [Lae'zel](../../creatures/laezel.md) may comment on the potential of the ring when both pieces are found: *"Hm - the other part of that ring. Once repaired, it could be useful."*
- [Karlach](../../creatures/karlach.md) will comment: *"Hey, I recognise this. Fits with the other part of that shattered ring. Progress!"*
- [Astarion](../../creatures/astarion.md) will mention: *"This looks familiar - the missing part from that ring. You will look lovely once you're fixed."*

## Bugs

- The game code shows that this ring should be named *"Magic Ring"* with the description *"Considered sacred by some gnomes and halflings, the gem set in this ring sparkles brilliantly."* due to its `Item Template`. However, when the game spawns items created via `Item Combination` it uses the `Stats` of the item, which pulls data from the `Parent Template` field instead of the `Item Template`, which in this case is `LOOT_GEN_Ring_A_Simple_Gold` and thus why this ring appears with the name and description that it has.
