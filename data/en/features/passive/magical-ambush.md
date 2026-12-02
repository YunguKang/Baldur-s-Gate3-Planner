---
id: magical-ambush
title_en: Magical Ambush
section: features/passive
source_url: https://bg3.wiki/wiki/Magical_Ambush
source_revision: 432817
source_lastmod: '2026-11-28T13:22:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class features
- Passive features
uids:
- MagicalAmbush
---

# Magical Ambush

**Magical Ambush** is a togglable passive gained by [Arcane Tricksters](../../classes/subclasses/arcane-trickster.md) at Level 9. Magical Ambush allows the Rogue to circumvent their target's defenses when casting spells while hidden.

## Description

While you are [Hiding](../../conditions/hiding.md), your targets have [Disadvantage](../../core-rules/advantage.md) on [Saving Throws](../../core-rules/saving-throws.md) against your [Spells](../../spells/spells.md).

## Technical details

UID

`MagicalAmbush`

Property flags: Highlighted

Stats functor context: `OnStatusApplied`

## Condition: Magical Ambush

**[Magical Ambush](https://bg3.wiki/wiki/Magical_Ambush_(condition))**

- Affected entity is [hidden](../../conditions/hiding.md). Creatures have [Disadvantage](../../core-rules/advantage.md) on [Saving Throws](../../core-rules/saving-throws.md) against its spells.

## How to learn

Classes:

- Class level 9: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md)

## Notes

- Most direct damage saving throw spells like [Burning Hands](../../spells/level-1/burning-hands.md) *do* apply the effect.
- Most direct control saving throw spells like [Hold Person](../../spells/level-2/hold-person.md) *do* apply the effect, but on the initial saving throw only.
- Most ground spells like [Wall of Fire](../../spells/level-4/wall-of-fire.md) and [Glyph of Warding](../../spells/level-3/glyph-of-warding.md) do *not* apply the effect.
- [Reduce](https://bg3.wiki/wiki/Reduce) and [Telekinesis](../../spells/level-5/telekinesis.md) are exceptions that do *not* apply the effect due to how they are coded.
