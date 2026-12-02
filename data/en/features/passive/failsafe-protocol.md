---
id: failsafe-protocol
title_en: Failsafe Protocol
section: features/passive
source_url: https://bg3.wiki/wiki/Failsafe_Protocol
source_revision: 448344
source_lastmod: '2026-11-28T13:22:51Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Bugs
- Passive features
uids:
- SelfDestruct_SteelWatcher
- Interrupt_SteelWatcher_Biped_SelfDestruct_Begin
- Interrupt_SteelWatcher_Biped_SelfDestruct_Begin_BanishingSmite
---

# Failsafe Protocol

**Failsafe Protocol** is a passive feature which grants a creature the ability to self-destruct in an explosion.

## Description

After losing a significant amount of [Hit Points](https://bg3.wiki/wiki/Hit_Points), this creature will begin a [Self-Detonation Protocol](https://bg3.wiki/wiki/Self-Detonation_Protocol) to eliminate all nearby threats. If it dies, it instantly [Detonates](https://bg3.wiki/wiki/Self-Detonate).

## Technical details

UID

`SelfDestruct_SteelWatcher`

Property flags: Highlighted

## Reaction: Self-Detonation Protocol

Self-Detonation Protocol

Initiate a countdown sequence that ends with [Self-Detonation](https://bg3.wiki/wiki/Self-Detonation_Protocol).

- UID `Interrupt_SteelWatcher_Biped_SelfDestruct_Begin`

## Reaction: Self-Detonation Protocol

Self-Detonation Protocol

Initiate a countdown sequence that ends with [Self-Detonation](https://bg3.wiki/wiki/Self-Detonation_Protocol).

- UID `Interrupt_SteelWatcher_Biped_SelfDestruct_Begin_BanishingSmite`

## Condition: Detonation Impending!

**[Detonation Impending!](https://bg3.wiki/wiki/Detonation_Impending!)**

Duration: 1 turn

- This Steel Watcher is preparing to [Self-Detonate](https://bg3.wiki/wiki/Self-Detonate).

## How to learn

Used by creatures:

- [Hellfire Watcher](https://bg3.wiki/wiki/Hellfire_Watcher), [Steel Watcher (creature)](https://bg3.wiki/wiki/Steel_Watcher_(creature))

## Notes

- The reaction is programmed to not apply [Detonation Impending!](https://bg3.wiki/wiki/Detonation_Impending!) if the Steel Watcher is [Blinded](https://bg3.wiki/wiki/Blinded_(status_group)).

## Bugs

- A separate reaction that is specifically triggered when the Steel Watcher is struck with Banishing Smite, `Interrupt_SteelWatcher_Biped_SelfDestruct_Begin_BanishingSmite`, *does* trigger even if the Steel Watcher is Blinded.
  - Only the [Level 5 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) version of Banishing Smite is checked for.
- Only damage that originates from "hits" will trigger this reaction, meaning that spells which deal damage but are successfully saved against by the Steel Watcher will not. This can lead to situations where the Steel Watcher should seemingly react to incoming damage but does not.
- The description incorrectly links to the [Steel Watcher Titan](https://bg3.wiki/wiki/Steel_Watcher_Titan) versions of Self-Detonation Protocol and [Self-Detonate](https://bg3.wiki/wiki/Self-Detonate_(Steel_Watcher_Titan)).
