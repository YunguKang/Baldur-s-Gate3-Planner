---
id: bind-pact-weapon
title_en: Bind Pact Weapon
section: features/actions
source_url: https://bg3.wiki/wiki/Bind_Pact_Weapon
source_revision: 416457
source_lastmod: '2026-11-28T13:24:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
uids:
- Shout_PactOfTheBlade_Bind
properties:
  Cost: Action
  Details: 'Range: Self'
---

# Bind Pact Weapon

> Not to be confused with [Bind Hexed Weapon](https://bg3.wiki/wiki/Bind_Hexed_Weapon)

**Bind Pact Weapon** is a class action available to [warlocks](https://bg3.wiki/wiki/Warlock) that choose [Pact of the Blade](https://bg3.wiki/wiki/Pact_of_the_Blade_(passive_feature)) at level 3. This is for binding existing weapons - to summon a new weapon, use [Pact of the Blade](https://bg3.wiki/wiki/Pact_of_the_Blade).

## Description

Bind to your main hand weapon. Its damage becomes magical, you cannot drop or throw it, and you become [Proficient](https://bg3.wiki/wiki/Proficient) with it if you weren't already.

You can only have 1 pact weapon at any time and it uses your [Charisma](https://bg3.wiki/wiki/Charisma) modifier.

The weapon returns to its previous state if you are more than 1.5 m (5 ft) away from it for more than 10 rounds.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**: Range: Self

## Technical details

UID

`Shout_PactOfTheBlade_Bind`

## Condition: Pact Weapon

**[Pact Weapon](https://bg3.wiki/wiki/Pact_Weapon)**

- The warlock bound to this weapon is always [Proficient](https://bg3.wiki/wiki/Proficiency) with it. The weapon's damage is magical.
- The weapon uses the caster's [Charisma modifier](https://bg3.wiki/wiki/Abilities#Ability_score_modifiers) for [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and damage rolls.
- Prevents the weapon from being dropped or otherwise disarmed.

## How to learn

Classes:

- Class level 3: [Warlock](https://bg3.wiki/wiki/Warlock)

## Bugs

- Despite the extra description, no code exists in the game that removes Pact Weapon from a weapon that is away from the Warlock.
- The Pact Weapon condition only get removed on respec if the weapon was equipped. Leaving the weapon in inventory wont remove it.
