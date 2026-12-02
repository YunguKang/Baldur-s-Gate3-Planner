---
id: legendary-resistance
title_en: Legendary Resistance
section: conditions
source_url: https://bg3.wiki/wiki/Legendary_Resistance
source_revision: 443890
source_lastmod: '2026-11-28T13:55:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- No stack ID
- No status groups
- Has tick type
- No stack type
- No stack priority
- No status properties
- Bugs
- Conditions
uids:
- LEGENDARY_RESISTANCE
- Interrupt_LegendaryResistance
---

# Legendary Resistance

**Legendary Resistance**

- Affected entity has a +10 bonus to its next [Saving Throw](https://bg3.wiki/wiki/Saving_Throw). This can be used 3 times.

## Technical details

UID

`LEGENDARY_RESISTANCE`

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): N/A

## Reaction: Legendary Resistance

Legendary Resistance

Increase your [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) result by 10.

- UID `Interrupt_LegendaryResistance`

## Notes

- Legendary Resistance only triggers on saving throw rolls made directly via a `SavingThrow()` function, and not on rolls that are made as part of an `ApplyStatus()` function, nor when made within a `ConditionResult()` function.

## Bugs

- Since Legendary Resistance uses the `IsFlatValueInterruptInteresting()` function as a condition, it does not trigger when a saving throw rolls a 1 or a 20, even if the saving throw was failed by less than 10, due to a flaw in that function's code.

## Creatures with Legendary Resistance

- [Balthazar](https://bg3.wiki/wiki/Balthazar)
- [Cazador Szarr](https://bg3.wiki/wiki/Cazador_Szarr)
- [Enver Gortash](https://bg3.wiki/wiki/Enver_Gortash)
- [Har'rak](https://bg3.wiki/wiki/Har%27rak)
- [Lyrthindor](https://bg3.wiki/wiki/Lyrthindor)
- [Manifestation of Tyranny](https://bg3.wiki/wiki/Manifestation_of_Tyranny)
- [Mystic Carrion](https://bg3.wiki/wiki/Mystic_Carrion)
- [Ptaris](https://bg3.wiki/wiki/Ptaris)
- [Sarevok Anchev](https://bg3.wiki/wiki/Sarevok_Anchev)
- [Tska'an](https://bg3.wiki/wiki/Tska%27an)
- [W'wargaz](https://bg3.wiki/wiki/W%27wargaz)

## Brief preview

+10 to next 3 [saving throws](https://bg3.wiki/wiki/Saving_throw)
