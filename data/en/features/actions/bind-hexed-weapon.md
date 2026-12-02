---
id: bind-hexed-weapon
title_en: Bind Hexed Weapon
section: features/actions
source_url: https://bg3.wiki/wiki/Bind_Hexed_Weapon
source_revision: 416456
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
- Patch 8 content
uids:
- Shout_Hexblade_Bind
properties:
  Cost: Action
---

# Bind Hexed Weapon

> Not to be confused with [Bind Pact Weapon](https://bg3.wiki/wiki/Bind_Pact_Weapon)

**Bind Hexed Weapon** is a class action available to [The Hexblade](https://bg3.wiki/wiki/The_Hexblade) warlocks that allows them to bind a weapon and apply Hexblade curses.

## Description

Bind to your main hand weapon. Its damage becomes magical, you cannot drop or throw it, and you become [Proficient](https://bg3.wiki/wiki/Proficient) with it if you weren't already. When you attack with this weapon, there is a chance*[See Notes]* that [Hexblade's Curse](https://bg3.wiki/wiki/Hexblade%27s_Curse_(condition)) will be applied to the target.

You can only have 1 pact weapon at any time.

The weapon returns to its previous state if you are more than 1.5 m (5 ft) away from it for more than 10 rounds.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)

## Technical details

UID

`Shout_Hexblade_Bind`

## Condition: Hexed Weapon

**[Hexed Weapon](https://bg3.wiki/wiki/Hexed_Weapon)**

- The warlock bound to this weapon is always [Proficient](https://bg3.wiki/wiki/Proficient) with it.
- The weapon's damage is magical and uses the warlock's [Charisma](https://bg3.wiki/wiki/Charisma) modifier.
- When the warlock attacks with this weapon, there is a chance that [Hexblade's Curse](https://bg3.wiki/wiki/Hexblade%27s_Curse_(condition)) will be applied to the target.

## How to learn

Classes:

- Class level 1: [The Hexblade](https://bg3.wiki/wiki/The_Hexblade)

## Notes

- The roll to apply Hexblade's Curse is made on a d20. A roll of 17 or more is required, and no modifiers are applied. This means it has a fixed 20% chance to apply and is unaffected by anything that adjusts dice rolls such as [Advantage](https://bg3.wiki/wiki/Advantage).
- The duration for Hexblade's Curse cannot be refreshed by attacking with a Hexed Weapon; it can only be applied to targets that are not currently cursed.

## Bugs

- Despite the extra description of a warlock's bound weapon returning *"to its previous state"*, no code exists in the game which removes *Hexed Weapon* from a weapon that is away from the Warlock.
- The Hexed Weapon condition is only removed on respec if the weapon is equipped while doing do; leaving the weapon in inventory does not remove it.
