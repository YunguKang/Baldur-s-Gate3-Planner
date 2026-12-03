---
id: hounds-omen
title_en: Hound's Omen
section: conditions
source_url: https://bg3.wiki/wiki/Hound's_Omen
source_revision: 443754
source_lastmod: '2026-11-28T13:56:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Conditions without sources
- Legacy condition section
- Conditions
- Patch 8 content
uids:
- OMEN_TECHNICAL
---

# Hound's Omen

**Hound's Omen**

- A dark omen that can be of [Acid](https://bg3.wiki/wiki/Acid), [Cold](https://bg3.wiki/wiki/Cold), [Fire](https://bg3.wiki/wiki/Fire), [Lightning](https://bg3.wiki/wiki/Lightning), [Poison](https://bg3.wiki/wiki/Poison), or [Thunder](https://bg3.wiki/wiki/Thunder).
- When damage of that type is dealt to the affected entity, the owner of the hound regains 1 [Sorcery Point](https://bg3.wiki/wiki/Sorcery_Point).

## Technical details

UID

`OMEN_TECHNICAL`

## Omen Rolling and how it functions

The Patch 8 update for Baldur's Gate 3 introduced a new script, `OmenRolling()`, to handle how the newly created `OMEN_ROLL` condition applies elemental effects. When triggered, the game first checks if the target already suffers from a specific omen, such as `OMEN_ACID`. If they do not, it calls a secondary function, `RollDieAgainstPercent()`. This function appears to be built on older code (`RollDieAgainstDC()`) and, while it technically includes a parameter for a Difficulty Class, it completely ignores it. Instead, this script simply rolls a die and checks if the result is even or odd by dividing the number by two and looking for a remainder.

This quirk reduces the entire calculation to a flat 50/50 coin toss. Because the game rolls for these conditions in a strict sequence rather than simultaneously, this mechanic creates a heavily skewed distribution: Acid is evaluated first and retains a true 50% application rate. Conversely, conditions at the very end of these lists, such as Thunder or Poison, only trigger if the previous four checks (Acid, Cold, Fire, and Lightning) all fail, leaving them with just a 3.125% chance of ever being applied.

### Bugged Ominous Bite

| Condition | Percentage of Application | Compounded Probability |
|---|---|---|
| [Omen of Acid](https://bg3.wiki/wiki/Omen_of_Acid) | 50% | 50% |
| [Omen of Cold](https://bg3.wiki/wiki/Omen_of_Cold) | 50% | 25% |
| [Omen of Fire](https://bg3.wiki/wiki/Omen_of_Fire) | 50% | 12.5% |
| [Omen of Lightning](https://bg3.wiki/wiki/Omen_of_Lightning) | 50% | 6.25% |
| [Omen of Thunder](https://bg3.wiki/wiki/Omen_of_Thunder) | 50% | 3.125% |
| [Omen of Poison](https://bg3.wiki/wiki/Omen_of_Poison) | 100% | 3.125% |

### Intended Ominous Bite

| Condition | Percentage of Application | Compounded Probability |
|---|---|---|
| [Omen of Acid](https://bg3.wiki/wiki/Omen_of_Acid) | 16.7% | 16.7% |
| [Omen of Cold](https://bg3.wiki/wiki/Omen_of_Cold) | 20% | 16.7% |
| [Omen of Fire](https://bg3.wiki/wiki/Omen_of_Fire) | 25% | 16.7% |
| [Omen of Lightning](https://bg3.wiki/wiki/Omen_of_Lightning) | 33% | 16.7% |
| [Omen of Thunder](https://bg3.wiki/wiki/Omen_of_Thunder) | 50% | 16.7% |
| [Omen of Poison](https://bg3.wiki/wiki/Omen_of_Poison) | 100% | 16.7% |
