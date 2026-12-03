---
id: ringless-gem
title_en: Ringless Gem
section: items/other
source_url: https://bg3.wiki/wiki/Ringless_Gem
source_revision: 438490
source_lastmod: '2026-11-24T21:01:20Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Misc items
- Common items
uids:
- QUEST_WYR_RinglessGemstone
- 219a9d40-41b3-4225-a187-64bbc8e96525
---

# Ringless Gem

The **Ringless Gem** is a common yet one-of-a-kind [Miscellaneous Item](https://bg3.wiki/wiki/Miscellaneous) that can be combined with the [Gemless Ring](https://bg3.wiki/wiki/Gemless_Ring). Primarily of use for bartering or sale to [Traders](https://bg3.wiki/wiki/Traders).

A gem that was cut to sit neatly in a ring.

## Properties

- [Miscellaneous Items](https://bg3.wiki/wiki/Miscellaneous)
- Rarity: Common
- Weight: 0.2 kg (0.4 lb)
- Price: 1 gp
- UID `QUEST_WYR_RinglessGemstone` UUID `219a9d40-41b3-4225-a187-64bbc8e96525`

## Where to find

Sold by [Ferg Drogher](https://bg3.wiki/wiki/Ferg_Drogher) in the [Rivington](https://bg3.wiki/wiki/Rivington) refugee camp at X: 45 Y: -98

## Notes

- This gem can be [combined](https://bg3.wiki/wiki/Combining) with the [Gemless Ring](https://bg3.wiki/wiki/Gemless_Ring) to create the [Tarnished Ring](https://bg3.wiki/wiki/Tarnished_Ring).

## Bugs

- The game code shows that the crafted ring should be named "Magic Ring" with the description "Considered sacred by some gnomes and halflings, the gem set in this ring sparkles brilliantly." due to its `Item Template`. However, when the game spawns items created via `Item Combination` it ignores `Item Template` and instead defaults to `Parent Template`, which in this case is `LOOT_GEN_Ring_A_Simple_Gold` and thus why the crafted ring appears with the name and description that it has.
