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

- A dark omen that can be of [Acid](../core-rules/damage-types/acid.md), [Cold](../core-rules/damage-types/cold.md), [Fire](../core-rules/damage-types/fire.md), [Lightning](../core-rules/damage-types/lightning.md), [Poison](../core-rules/damage-types/poison.md), or [Thunder](../core-rules/damage-types/thunder.md).
- When damage of that type is dealt to the affected entity, the owner of the hound regains 1 [Sorcery Point](../core-rules/sorcery-point.md).

## Technical details

UID

`OMEN_TECHNICAL`

## Omen Rolling and how it functions

The Patch 8 update for Baldur's Gate 3 introduced a new script, `OmenRolling()`, to handle how the newly created `OMEN_ROLL` condition applies elemental effects. When triggered, the game first checks if the target already suffers from a specific omen, such as `OMEN_ACID`. If they do not, it calls a secondary function, `RollDieAgainstPercent()`. This function appears to be built on older code (`RollDieAgainstDC()`) and, while it technically includes a parameter for a Difficulty Class, it completely ignores it. Instead, this script simply rolls a die and checks if the result is even or odd by dividing the number by two and looking for a remainder.

This quirk reduces the entire calculation to a flat 50/50 coin toss. Because the game rolls for these conditions in a strict sequence rather than simultaneously, this mechanic creates a heavily skewed distribution: Acid is evaluated first and retains a true 50% application rate. Conversely, conditions at the very end of these lists, such as Thunder or Poison, only trigger if the previous four checks (Acid, Cold, Fire, and Lightning) all fail, leaving them with just a 3.125% chance of ever being applied.

### Bugged Ominous Bite

| Condition | Percentage of Application | Compounded Probability |
|---|---|---|
| [Omen of Acid](omen-of-acid.md) | 50% | 50% |
| [Omen of Cold](omen-of-cold.md) | 50% | 25% |
| [Omen of Fire](omen-of-fire.md) | 50% | 12.5% |
| [Omen of Lightning](omen-of-lightning.md) | 50% | 6.25% |
| [Omen of Thunder](omen-of-thunder.md) | 50% | 3.125% |
| [Omen of Poison](omen-of-poison.md) | 100% | 3.125% |

### Intended Ominous Bite

| Condition | Percentage of Application | Compounded Probability |
|---|---|---|
| [Omen of Acid](omen-of-acid.md) | 16.7% | 16.7% |
| [Omen of Cold](omen-of-cold.md) | 20% | 16.7% |
| [Omen of Fire](omen-of-fire.md) | 25% | 16.7% |
| [Omen of Lightning](omen-of-lightning.md) | 33% | 16.7% |
| [Omen of Thunder](omen-of-thunder.md) | 50% | 16.7% |
| [Omen of Poison](omen-of-poison.md) | 100% | 16.7% |
