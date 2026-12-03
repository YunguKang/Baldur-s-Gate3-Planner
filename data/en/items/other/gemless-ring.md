---
id: gemless-ring
title_en: Gemless Ring
section: items/other
source_url: https://bg3.wiki/wiki/Gemless_Ring
source_revision: 438491
source_lastmod: '2026-11-24T21:01:20Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Misc items
- Common items
uids:
- QUEST_WYR_GemlessRing
- 90b745f4-5166-49a5-9225-1234dde533ae
---

# Gemless Ring

The **Gemless Ring** is a common yet one-of-a-kind [Miscellaneous Item](miscellaneous.md) that can be combined with the [Ringless Gem](ringless-gem.md). Primarily of use for bartering or sale to [Traders](../../core-rules/traders.md).

A ring that looks to have been deprived of its gem.

## Properties

- [Miscellaneous Items](miscellaneous.md)
- Rarity: Common
- Weight: 0.2 kg (0.4 lb)
- Price: 1 gp
- UID `QUEST_WYR_GemlessRing` UUID `90b745f4-5166-49a5-9225-1234dde533ae`

## Where to find

- Looted from the [Refugee Corpse](../../creatures/garrett.md) on the cliffs of northeastern [Rivington](../../locations/rivington.md) at X: 46 Y: 66

## Notes

- This ring can be [combined](../../core-rules/combining.md) with the [Ringless Gem](ringless-gem.md) to create the [Tarnished Ring](../../equipment/rings/tarnished-ring.md).
- Using [Speak with Dead](../../spells/level-3/speak-with-dead.md) on the corpse holding the ring and learning about the Gemless Ring allows the party to bypass the check to access [Ferg Drogher](../../creatures/ferg-drogher.md)'s secret stock.

## Bugs

- The game code shows that the crafted ring should be named "Magic Ring" with the description "Considered sacred by some gnomes and halflings, the gem set in this ring sparkles brilliantly." due to its `Item Template`. However, when the game spawns items created via `Item Combination` it ignores `Item Template` and instead defaults to `Parent Template`, which in this case is `LOOT_GEN_Ring_A_Simple_Gold` and thus why the crafted ring appears with the name and description that it has.
