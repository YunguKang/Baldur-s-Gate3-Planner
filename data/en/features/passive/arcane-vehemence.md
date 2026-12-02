---
id: arcane-vehemence
title_en: Arcane Vehemence
section: features/passive
source_url: https://bg3.wiki/wiki/Arcane_Vehemence
source_revision: 434131
source_lastmod: '2026-11-28T13:23:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- UNI_Bow_SpellslotRecharge_Passive
properties:
  _: 'Recharge: Short rest'
---

# Arcane Vehemence

**Arcane Vehemence** is a passive feature that restores a spell slot when you land a critical hit.

## Description

Once per [Short Rest](https://bg3.wiki/wiki/Short_Rest), you regain a Level 1 [spell slot](https://bg3.wiki/wiki/Spell_Slot) when you land a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit) with the Spellthief.

## Properties

- **Details**

- Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## Technical details

UID

`UNI_Bow_SpellslotRecharge_Passive`

Property flags: OncePerShortRest

Stats functor context: `OnDamage`

## How to learn

Granted by the weapons:

- [Spellthief](https://bg3.wiki/wiki/Spellthief)

## Notes

- Arcane Vehemence cannot restore a [Level 1 Warlock Spell Slot](https://bg3.wiki/wiki/Spells#Pact_Magic) (or higher).
- This passive can restore the [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) created by [Elixir of Arcane Cultivation](https://bg3.wiki/wiki/Elixir_of_Arcane_Cultivation), even for a Warlock.
- Guaranteed critical hits are the most reliable way to trigger Arcane Vehemence, such as a point-blank shot against enemies that are under [Sleeping](https://bg3.wiki/wiki/Sleeping), [Hold Person](https://bg3.wiki/wiki/Hold_Person_(condition)), or [Knocked Out](https://bg3.wiki/wiki/Knocked_Out).

## Bugs

- Arcane Vehemence triggers even if the wielder is not missing a [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots), or has none to begin with, wasting the passive until the next short rest.
