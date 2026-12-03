---
id: letter-from-kagha
title_en: Letter from Kagha
section: items/books
source_url: https://bg3.wiki/wiki/Letter_from_Kagha
source_revision: 420405
source_lastmod: '2026-11-24T21:08:44Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Notes
- Common items
uids:
- S_EPI_Letter_Kagha
- c0de891b-f804-4d89-953d-97c5dcd54946
---

# Letter from Kagha

**Letter from Kagha** is one of the letters the player character can receive in the [Epilogue](../../quests/acts/epilogue.md).

A plain, unadorned note.

## Properties

- [Notes](../../lore/notes.md)
- Author: [Kagha](../../creatures/kagha.md)
- Rarity: Common
- Weight: 0.05 kg (0.1 lb)
- Price: 14 gp
- UID `S_EPI_Letter_Kagha` UUID `c0de891b-f804-4d89-953d-97c5dcd54946`

## Where to find

- Within the [Chest of Grateful Words](../other/chest-of-grateful-words.md)

## Text

My friend,

In my long life, I have walked many paths, some dogged by shadows, others covered in thorns and bramble. But none has been more difficult to tread than that of forgiveness. [Silvanus'](../../creatures/silvanus.md) forgiveness, my fellow druids' forgiveness - and, I hope, your forgiveness too.

Where I was the roiling storm, [Archdruid Francesca of the High Forest](../../unsorted/francesca.md) is the warm afternoon sun. She has named me initiate once more, a title I accepted with grace. I fancied myself a mother, yet she has taught me that I am still the greenest of shoots. Still growing, still reaching for the light.

The [Emerald Grove](../../locations/emerald-grove.md) hums with new harmony. How I wish you could hear it.

With undying gratitude,

Kagha

## Notes

- Contingent on Kagha surviving [Act One](../../quests/acts/act-one.md) and repenting.
- This letter is currently only obtainable in one specific way. Kagha must be convinced to kick out the [Shadow Druids](../../lore/shadow-druids.md) and end the ritual, and after this, the party must leave the [Emerald Grove](../../locations/emerald-grove.md) and Act One without ever dealing with the goblins. This is because, for it to be sent, it is checked if the flag `DEN_GroveHostileState_04a03da4-b046-4332-9e1e-d6719626c210` is set on default, but it is almost never set this way. This flag checks if the state of the Grove changes to anything that is not in the default state list, and when the tieflings leave the Grove, the state is changed to `DEN_State_Final`, which is not in the default state list. Thus, the flag cannot be set on default, and the letter cannot be sent, unless the tieflings remain in the Grove.
