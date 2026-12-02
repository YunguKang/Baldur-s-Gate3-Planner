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

- Affected entity has a +10 bonus to its next [Saving Throw](../core-rules/saving-throws.md). This can be used 3 times.

## Technical details

UID

`LEGENDARY_RESISTANCE`

[Loses duration](../core-rules/conditions.md): N/A

## Reaction: Legendary Resistance

Legendary Resistance

Increase your [Saving Throw](../core-rules/saving-throws.md) result by 10.

- UID `Interrupt_LegendaryResistance`

## Notes

- Legendary Resistance only triggers on saving throw rolls made directly via a `SavingThrow()` function, and not on rolls that are made as part of an `ApplyStatus()` function, nor when made within a `ConditionResult()` function.

## Bugs

- Since Legendary Resistance uses the `IsFlatValueInterruptInteresting()` function as a condition, it does not trigger when a saving throw rolls a 1 or a 20, even if the saving throw was failed by less than 10, due to a flaw in that function's code.

## Creatures with Legendary Resistance

- [Balthazar](../creatures/balthazar.md)
- [Cazador Szarr](../creatures/cazador-szarr.md)
- [Enver Gortash](../creatures/enver-gortash.md)
- [Har'rak](../creatures/harrak.md)
- [Lyrthindor](https://bg3.wiki/wiki/Lyrthindor)
- [Manifestation of Tyranny](../creatures/manifestation-of-tyranny.md)
- [Mystic Carrion](../creatures/mystic-carrion.md)
- [Ptaris](https://bg3.wiki/wiki/Ptaris)
- [Sarevok Anchev](../creatures/sarevok-anchev.md)
- [Tska'an](../creatures/tskaan.md)
- [W'wargaz](https://bg3.wiki/wiki/W'wargaz)

## Brief preview

+10 to next 3 [saving throws](../core-rules/saving-throws.md)
