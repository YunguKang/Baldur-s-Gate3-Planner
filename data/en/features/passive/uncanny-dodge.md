---
id: uncanny-dodge
title_en: Uncanny Dodge
section: features/passive
source_url: https://bg3.wiki/wiki/Uncanny_Dodge
source_revision: 447511
source_lastmod: '2026-11-28T13:22:17Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
- Toggleable passive features
- Sources of damage reduction
uids:
- UncannyDodge
properties:
  Details:
  - 'Cost: Reaction'
  - Toggleable
---

# Uncanny Dodge

**Uncanny Dodge** is a togglable passive gained by [Rogues](https://bg3.wiki/wiki/Rogue) at Level 5. Uncanny Dodge allows the Rogue to reduce incoming damage once per round.

## Description

Use your lightning-quick reflexes to protect yourself. When an attack hits you, you only take half the usual damage.

## Properties

- **Details**
  - Cost: [Reaction](https://bg3.wiki/wiki/Resources#Reaction)
  - Toggleable

## Technical details

UID

`UncannyDodge`

Property flags: IsToggled, ToggledDefaultAddToHotbar, ToggledDefaultOn

Enabled context: `OnDamaged`, `OnStatusApplied`, `OnTurn`

Stats functor context: `OnDamaged`

## How to learn

Classes:

- Class level 5: [Rogue](https://bg3.wiki/wiki/Rogue)

Used by creatures:

- [Araj Oblodra](https://bg3.wiki/wiki/Araj_Oblodra), [Assassin's Folly](https://bg3.wiki/wiki/Assassin%27s_Folly), [Dolor](https://bg3.wiki/wiki/Dolor), [Earspoon](https://bg3.wiki/wiki/Earspoon), [Elliot](https://bg3.wiki/wiki/Elliot), [Farlin](https://bg3.wiki/wiki/Farlin), [Fishbait Arno](https://bg3.wiki/wiki/Fishbait_Arno), [Friol](https://bg3.wiki/wiki/Friol), [Gergerann](https://bg3.wiki/wiki/Gergerann), [Huido](https://bg3.wiki/wiki/Huido), [Ironhand Grenadier](https://bg3.wiki/wiki/Ironhand_Grenadier), [Lady Lockjaw](https://bg3.wiki/wiki/Lady_Lockjaw), [Nine-Fingers Keene](https://bg3.wiki/wiki/Nine-Fingers_Keene), [Orin](https://bg3.wiki/wiki/Orin), [Quenora Grisly](https://bg3.wiki/wiki/Quenora_Grisly), [Snapbone](https://bg3.wiki/wiki/Snapbone), [Terse Torvalt](https://bg3.wiki/wiki/Terse_Torvalt), [Zhent Elf](https://bg3.wiki/wiki/Zhent_Elf), [Zhent Half-Elven](https://bg3.wiki/wiki/Zhent_Half-Elven), [Zhentmodeus](https://bg3.wiki/wiki/Zhentmodeus)

## Notes

- Although Uncanny Dodge generally requires that the user has a [Reaction](https://bg3.wiki/wiki/Resources#Reaction) available; it functions as a passive toggle ability rather than a proper [reaction](https://bg3.wiki/wiki/Reactions) whose triggering behaviour can be configured in the Reactions tab, and it does not actually consume the user's [Reaction](https://bg3.wiki/wiki/Resources#Reaction) (see bugs).
  - The toggle has 3 states: toggled on, toggled off, and unavailable (grey). It is triggered and applies its effect when in the "toggled on" state.
- Though the description says "When an attack hits you", Uncanny Dodge can actually trigger on *any* received damage. This includes damage from saving throw spells like [Fireball](https://bg3.wiki/wiki/Fireball), [fall damage](https://bg3.wiki/wiki/Fall_damage), or even self-damage from [Transfuse Health](https://bg3.wiki/wiki/Transfuse_Health).
- Uncanny Dodge is one of a very small handful of multiplicative damage reductions which stack with [resistance](https://bg3.wiki/wiki/Resistance). Most other features that reduce damage by half such as [Dampen Elements](https://bg3.wiki/wiki/Dampen_Elements), [Aura of Warding](https://bg3.wiki/wiki/Aura_of_Warding), or [Warding Bond](https://bg3.wiki/wiki/Warding_Bond) do so by granting resistance. Since resistances cannot stack, the damage reductions from such effects also cannot stack with each other. However, since Uncanny Dodge is implemented differently, it *can* stack with these sources of resistances for a total of 75% damage reduction.
- Uncanny Dodge can be triggered multiple times per round (see bugs).

## Bugs

Uncanny Dodge has several bugs related to reaction mechanics.[1]

- It consumes the attacker's [Reaction](https://bg3.wiki/wiki/Resources#Reaction) when triggered rather than the user/defender.
- It can trigger multiple times in the same turn if hit by different attackers.
  - It is unable to be triggered until the user's next turn when it enters the "toggled off" state. It enters the "toggled off" state when the attacker does not have a [Reaction](https://bg3.wiki/wiki/Resources#Reaction), but the defender does.
  - It is temporarily unable to be triggered when in the "unavailable (grey)" state. It enters this state after being triggered while the attacker has a [Reaction](https://bg3.wiki/wiki/Resources#Reaction) and also when the defender has no [Reaction](https://bg3.wiki/wiki/Resources#Reaction).
  - It can be reactivated into the "toggled on" state from "unavailable (grey)" when both the attacker and defender have a [Reaction](https://bg3.wiki/wiki/Resources#Reaction) available.
  - Certain status applications can help to prevent the "toggled off" state and cycle Uncanny Dodge back to "toggled on" even when the user/defender does not have a [Reaction](https://bg3.wiki/wiki/Resources#Reaction) available.
    - [Rippling Force Mail](https://bg3.wiki/wiki/Rippling_Force_Mail) (physical damage)
    - [Armour of Agathys](https://bg3.wiki/wiki/Armour_of_Agathys_(condition)) (melee only)
    - [Bided Time](https://bg3.wiki/wiki/Bided_Time) (melee only)
    - [Fire Shield](https://bg3.wiki/wiki/Fire_Shield) (melee only)
    - [Mantle of Inspiration](https://bg3.wiki/wiki/Mantle_of_Inspiration_(condition)) (melee only)
    - [Arcane Ward](https://bg3.wiki/wiki/Arcane_Ward_(condition))
    - [Dark Justiciar Half-Plate (Very Rare)](https://bg3.wiki/wiki/Dark_Justiciar_Half-Plate_(Very_Rare))
    - [Rage](https://bg3.wiki/wiki/Rage_(condition))
- If it is the user character's turn and Uncanny Dodge is in the "unavailable (grey)" state, but the user has a [Reaction](https://bg3.wiki/wiki/Resources#Reaction) available, then they can change it back to "toggled on" by applying a status to themself. The easiest way to do this is to toggle [Non-Lethal Damage](https://bg3.wiki/wiki/Non-Lethal_Damage).

## Brief preview

Can use a [reaction](https://bg3.wiki/wiki/Reaction) to reduce the damage of an incoming hit by half.

1. ↑ A detailed explanation of how it works in patch 8 can be found in [this reddit post](https://www.reddit.com/r/BG3Builds/comments/1r7e3yr/uncanny_dodge_how_it_actually_works_and_why_it/)
