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

Once per [Short Rest](../../core-rules/resting.md), you regain a Level 1 [spell slot](../../spells/spells.md) when you land a [Critical Hit](../../core-rules/critical-hit.md) with the Spellthief.

## Properties

- **Details**

- Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`UNI_Bow_SpellslotRecharge_Passive`

Property flags: OncePerShortRest

Stats functor context: `OnDamage`

## How to learn

Granted by the weapons:

- [Spellthief](../../equipment/weapons/spellthief.md)

## Notes

- Arcane Vehemence cannot restore a [Level 1 Warlock Spell Slot](../../spells/spells.md) (or higher).
- This passive can restore the [Level 1 Spell Slot](../../spells/spells.md) created by [Elixir of Arcane Cultivation](../../items/consumables/elixir-of-arcane-cultivation.md), even for a Warlock.
- Guaranteed critical hits are the most reliable way to trigger Arcane Vehemence, such as a point-blank shot against enemies that are under [Sleeping](../../conditions/sleeping.md), [Hold Person](../../conditions/hold-person-condition.md), or [Knocked Out](../../conditions/knocked-out.md).

## Bugs

- Arcane Vehemence triggers even if the wielder is not missing a [Level 1 Spell Slot](../../spells/spells.md), or has none to begin with, wasting the passive until the next short rest.
