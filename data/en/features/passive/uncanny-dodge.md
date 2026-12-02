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

**Uncanny Dodge** is a togglable passive gained by [Rogues](../../classes/rogue.md) at Level 5. Uncanny Dodge allows the Rogue to reduce incoming damage once per round.

## Description

Use your lightning-quick reflexes to protect yourself. When an attack hits you, you only take half the usual damage.

## Properties

- **Details**
  - Cost: [Reaction](../../core-rules/resources.md)
  - Toggleable

## Technical details

UID

`UncannyDodge`

Property flags: IsToggled, ToggledDefaultAddToHotbar, ToggledDefaultOn

Enabled context: `OnDamaged`, `OnStatusApplied`, `OnTurn`

Stats functor context: `OnDamaged`

## How to learn

Classes:

- Class level 5: [Rogue](../../classes/rogue.md)

Used by creatures:

- [Araj Oblodra](../../creatures/araj-oblodra.md), [Assassin's Folly](https://bg3.wiki/wiki/Assassin's_Folly), [Dolor](../../creatures/dolor.md), [Earspoon](https://bg3.wiki/wiki/Earspoon), [Elliot](https://bg3.wiki/wiki/Elliot), [Farlin](../../creatures/farlin.md), [Fishbait Arno](https://bg3.wiki/wiki/Fishbait_Arno), [Friol](../../creatures/friol.md), [Gergerann](https://bg3.wiki/wiki/Gergerann), [Huido](https://bg3.wiki/wiki/Huido), [Ironhand Grenadier](https://bg3.wiki/wiki/Ironhand_Grenadier), [Lady Lockjaw](https://bg3.wiki/wiki/Lady_Lockjaw), [Nine-Fingers Keene](../../creatures/nine-fingers-keene.md), [Orin](../../creatures/orin.md), [Quenora Grisly](https://bg3.wiki/wiki/Quenora_Grisly), [Snapbone](https://bg3.wiki/wiki/Snapbone), [Terse Torvalt](https://bg3.wiki/wiki/Terse_Torvalt), [Zhent Elf](https://bg3.wiki/wiki/Zhent_Elf), [Zhent Half-Elven](https://bg3.wiki/wiki/Zhent_Half-Elven), [Zhentmodeus](https://bg3.wiki/wiki/Zhentmodeus)

## Notes

- Although Uncanny Dodge generally requires that the user has a [Reaction](../../core-rules/resources.md) available; it functions as a passive toggle ability rather than a proper [reaction](../../core-rules/reactions.md) whose triggering behaviour can be configured in the Reactions tab, and it does not actually consume the user's [Reaction](../../core-rules/resources.md) (see bugs).
  - The toggle has 3 states: toggled on, toggled off, and unavailable (grey). It is triggered and applies its effect when in the "toggled on" state.
- Though the description says "When an attack hits you", Uncanny Dodge can actually trigger on *any* received damage. This includes damage from saving throw spells like [Fireball](../../spells/level-3/fireball.md), [fall damage](https://bg3.wiki/wiki/Fall_damage), or even self-damage from [Transfuse Health](../illithid-powers/transfuse-health.md).
- Uncanny Dodge is one of a very small handful of multiplicative damage reductions which stack with [resistance](../../core-rules/resistances.md). Most other features that reduce damage by half such as [Dampen Elements](dampen-elements.md), [Aura of Warding](../actions/aura-of-warding.md), or [Warding Bond](../../spells/level-2/warding-bond.md) do so by granting resistance. Since resistances cannot stack, the damage reductions from such effects also cannot stack with each other. However, since Uncanny Dodge is implemented differently, it *can* stack with these sources of resistances for a total of 75% damage reduction.
- Uncanny Dodge can be triggered multiple times per round (see bugs).

## Bugs

Uncanny Dodge has several bugs related to reaction mechanics.[1]

- It consumes the attacker's [Reaction](../../core-rules/resources.md) when triggered rather than the user/defender.
- It can trigger multiple times in the same turn if hit by different attackers.
  - It is unable to be triggered until the user's next turn when it enters the "toggled off" state. It enters the "toggled off" state when the attacker does not have a [Reaction](../../core-rules/resources.md), but the defender does.
  - It is temporarily unable to be triggered when in the "unavailable (grey)" state. It enters this state after being triggered while the attacker has a [Reaction](../../core-rules/resources.md) and also when the defender has no [Reaction](../../core-rules/resources.md).
  - It can be reactivated into the "toggled on" state from "unavailable (grey)" when both the attacker and defender have a [Reaction](../../core-rules/resources.md) available.
  - Certain status applications can help to prevent the "toggled off" state and cycle Uncanny Dodge back to "toggled on" even when the user/defender does not have a [Reaction](../../core-rules/resources.md) available.
    - [Rippling Force Mail](../../equipment/armour/rippling-force-mail.md) (physical damage)
    - [Armour of Agathys](https://bg3.wiki/wiki/Armour_of_Agathys_(condition)) (melee only)
    - [Bided Time](../../equipment/armour/bided-time.md) (melee only)
    - [Fire Shield](../../spells/level-4/fire-shield.md) (melee only)
    - [Mantle of Inspiration](https://bg3.wiki/wiki/Mantle_of_Inspiration_(condition)) (melee only)
    - [Arcane Ward](../../conditions/arcane-ward-condition.md)
    - [Dark Justiciar Half-Plate (Very Rare)](../../equipment/armour/dark-justiciar-half-plate-very-rare.md)
    - [Rage](../../conditions/rage-condition.md)
- If it is the user character's turn and Uncanny Dodge is in the "unavailable (grey)" state, but the user has a [Reaction](../../core-rules/resources.md) available, then they can change it back to "toggled on" by applying a status to themself. The easiest way to do this is to toggle [Non-Lethal Damage](https://bg3.wiki/wiki/Non-Lethal_Damage).

## Brief preview

Can use a [reaction](../../core-rules/resources.md) to reduce the damage of an incoming hit by half.

1. ↑ A detailed explanation of how it works in patch 8 can be found in [this reddit post](https://www.reddit.com/r/BG3Builds/comments/1r7e3yr/uncanny_dodge_how_it_actually_works_and_why_it/)
