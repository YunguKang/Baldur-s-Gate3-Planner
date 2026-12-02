---
id: slow-fall
title_en: Slow Fall
section: features/passive
source_url: https://bg3.wiki/wiki/Slow_Fall
source_revision: 433161
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- SlowFall
properties:
  Details: 'Cost: Reaction'
---

# Slow Fall

**Slow Fall** is a toggleable passive feature gained by [Monks](../../classes/monk.md) at Level 4. Slow Fall allows the Monk to gain Resistance to [falling damage](../../core-rules/falling-damage.md).

## Description

When you fall, you can use your reaction to gain [Resistance](../../core-rules/resistances.md) to Falling damage.

## Properties

- **Details**: Cost: [Reaction](../../core-rules/resources.md)

## Technical details

UID

`SlowFall`

Property flags: Highlighted, IsToggled, ToggledDefaultAddToHotbar, ToggledDefaultOn

Enabled context: `OnStatusRemove`, `OnStatusRemoved`, `OnTurn`

## How to learn

Classes:

- Class level 4: [Monk](../../classes/monk.md)

Used by creatures:

- [G'imre](https://bg3.wiki/wiki/G'imre), [Ghik'lir](https://bg3.wiki/wiki/Ghik'lir), [Hr'ack'la](https://bg3.wiki/wiki/Hr'ack'la), [Jyd'i'](https://bg3.wiki/wiki/Jyd'i'), [K'i'lar](https://bg3.wiki/wiki/K'i'lar), [Lir'i'c](../../creatures/liric.md), [Lord Amber's Bodyguard](https://bg3.wiki/wiki/Lord_Amber's_Bodyguard), [Luke](https://bg3.wiki/wiki/Luke), [M'i'hayk](https://bg3.wiki/wiki/M'i'hayk), [Mask of Terror (The Blushing Mermaid)](https://bg3.wiki/wiki/Mask_of_Terror_(The_Blushing_Mermaid)), [Mir'ic](https://bg3.wiki/wiki/Mir'ic), [Nyk](https://bg3.wiki/wiki/Nyk), [Orpheus](../../creatures/orpheus.md), [Phase](../../creatures/phase.md), [Sh'ari](https://bg3.wiki/wiki/Sh'ari), [Verik](https://bg3.wiki/wiki/Verik), [Way of the Profane Ki](https://bg3.wiki/wiki/Way_of_the_Profane_Ki), [Zelrin](https://bg3.wiki/wiki/Zelrin)

## Notes

- Slow Fall differs from its implementation in the DnD 5e ruleset, where it reduces falling damage equal to five times the character's monk level.

## Bugs

- Slow Fall toggles off upon losing a [Reaction](../../core-rules/resources.md) for any reason and the toggle button is disabled while a reaction is unavailable.
- If Slow Fall triggers in real-time mode, it does not consume a reaction and therefore does not toggle off at that moment, but it nonetheless does not trigger again until retoggled.
