---
id: mantle-of-inspiration-passive-feature
title_en: Mantle of Inspiration (passive feature)
section: features/passive
source_url: https://bg3.wiki/wiki/Mantle_of_Inspiration_(passive_feature)
source_revision: 432828
source_lastmod: '2026-11-28T13:27:13Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
- Patch 8 content
uids:
- MantleOfInspiration
---

# Mantle of Inspiration (passive feature)

**Mantle of Inspiration** is a passive feature that protects the user with a mantle that charms enemies that hit them.

## Description

Imbued with bardic vigour. When a creature hits you with a melee attack, they become [Charmed](../../conditions/charmed.md).

## Technical details

UID

`MantleOfInspiration`

Property flags: Highlighted

Stats functor context: `OnAttacked`

## Condition: Charmed

**[Charmed](../../conditions/charmed.md)**

Duration: 1 turn

- Cannot attack the spellcaster. The spellcaster has [Advantage](../../core-rules/advantage.md) on [Charisma](../../core-rules/abilities/charisma.md) [Checks](../../core-rules/abilities.md) in dialogue.

## How to learn

Other ways to learn:

- Applied by the [Mantle of Inspiration](../../conditions/mantle-of-inspiration-condition.md) condition.

## Notes

- The charm effect does not protect against various [Multiattack](../../disambiguation/multiattack.md) abilities. It charms the attacker after the first hit of the multiattack but this does not prevent the subsequent attacks in the sequence. It works properly against enemies making multiple separate attacks through [Extra Attack](extra-attack.md) or similar effects.
