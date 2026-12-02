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

**Slow Fall** is a toggleable passive feature gained by [Monks](https://bg3.wiki/wiki/Monk) at Level 4. Slow Fall allows the Monk to gain Resistance to [falling damage](https://bg3.wiki/wiki/Falling_damage).

## Description

When you fall, you can use your reaction to gain [Resistance](https://bg3.wiki/wiki/Resistance) to Falling damage.

## Properties

- **Details**: Cost: [Reaction](https://bg3.wiki/wiki/Resources#Reaction)

## Technical details

UID

`SlowFall`

Property flags: Highlighted, IsToggled, ToggledDefaultAddToHotbar, ToggledDefaultOn

Enabled context: `OnStatusRemove`, `OnStatusRemoved`, `OnTurn`

## How to learn

Classes:

- Class level 4: [Monk](https://bg3.wiki/wiki/Monk)

Used by creatures:

- [G'imre](https://bg3.wiki/wiki/G%27imre), [Ghik'lir](https://bg3.wiki/wiki/Ghik%27lir), [Hr'ack'la](https://bg3.wiki/wiki/Hr%27ack%27la), [Jyd'i'](https://bg3.wiki/wiki/Jyd%27i%27), [K'i'lar](https://bg3.wiki/wiki/K%27i%27lar), [Lir'i'c](https://bg3.wiki/wiki/Lir%27i%27c), [Lord Amber's Bodyguard](https://bg3.wiki/wiki/Lord_Amber%27s_Bodyguard), [Luke](https://bg3.wiki/wiki/Luke), [M'i'hayk](https://bg3.wiki/wiki/M%27i%27hayk), [Mask of Terror (The Blushing Mermaid)](https://bg3.wiki/wiki/Mask_of_Terror_(The_Blushing_Mermaid)), [Mir'ic](https://bg3.wiki/wiki/Mir%27ic), [Nyk](https://bg3.wiki/wiki/Nyk), [Orpheus](https://bg3.wiki/wiki/Orpheus), [Phase](https://bg3.wiki/wiki/Phase), [Sh'ari](https://bg3.wiki/wiki/Sh%27ari), [Verik](https://bg3.wiki/wiki/Verik), [Way of the Profane Ki](https://bg3.wiki/wiki/Way_of_the_Profane_Ki), [Zelrin](https://bg3.wiki/wiki/Zelrin)

## Notes

- Slow Fall differs from its implementation in the DnD 5e ruleset, where it reduces falling damage equal to five times the character's monk level.

## Bugs

- Slow Fall toggles off upon losing a [Reaction](https://bg3.wiki/wiki/Resources#Reaction) for any reason and the toggle button is disabled while a reaction is unavailable.
- If Slow Fall triggers in real-time mode, it does not consume a reaction and therefore does not toggle off at that moment, but it nonetheless does not trigger again until retoggled.
