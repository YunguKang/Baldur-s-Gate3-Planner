---
id: the-shadow-itself
title_en: The Shadow Itself
section: features/passive
source_url: https://bg3.wiki/wiki/The_Shadow_Itself
source_revision: 433950
source_lastmod: '2026-11-28T23:33:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- UNI_DarkUrge_Stealth_Expertise_Passive
properties:
  _: 'Recharge: Per turn'
---

# The Shadow Itself

**The Shadow Itself** is a passive feature that cloaks the wearer in invisibility whenever they kill an enemy.

## Description

Once per turn when you kill an enemy, shroud yourself in primeval darkness to become [Invisible](https://bg3.wiki/wiki/Invisible) for 2 turns.

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`UNI_DarkUrge_Stealth_Expertise_Passive`

Property flags: OncePerTurn

Stats functor context: `OnDamage`

## Condition: Invisible

**[Invisible](https://bg3.wiki/wiki/Invisible)**

Duration: 2 turns

- Has [Advantage](https://bg3.wiki/wiki/Advantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and imposes [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on enemy Attack Rolls.

Invisibility ends early if the invisible entity attacks, casts another spell, interacts with an object, takes an action or bonus action, or is damaged.

## How to learn

Granted by the equipment:

- [The Deathstalker Mantle](https://bg3.wiki/wiki/The_Deathstalker_Mantle)

## Notes

- **The Shadow Itself** only triggers once per turn, and only does so if the character kills an enemy directly while in combat mode. Examples of kills that do not trigger this effect include, but are not limited to:
  - Indirect kills, such as attacking an incendiary barrel that then burns a nearby enemy to death.[*verify*]
  - Killing an opponent by sniper-shot with a bow, out of combat.
  - A creature killed from the wearer's casting of [Cloud of Daggers](https://bg3.wiki/wiki/Cloud_of_Daggers)
- If a 'homing' weapon such as [Returning Pike](https://bg3.wiki/wiki/Returning_Pike) deals the killing blow to an enemy, then the weapon's return animation will cause the invisibility to end early.
- If the Dark Urge is played as origin and either [Alfira](https://bg3.wiki/wiki/Alfira) or [Quil](https://bg3.wiki/wiki/Quil_Grootslang) are killed in camp by another (e.g., [Astarion](https://bg3.wiki/wiki/Astarion)) before finishing the Long Rest, conversation options in camp next morning proceed as if the player character killed them, and Sceleritas still meets with them upon their next Long rest, but does not reward the cape.

## Bugs

- There is a bug involving this item with the [Illithid power](https://bg3.wiki/wiki/Illithid_powers) [Cull the Weak](https://bg3.wiki/wiki/Cull_the_Weak). If the equipping character has **The Shadow Itself** activated and kills a target, the effect does not activate (or immediately gets cancelled).
- In [Honour Mode](https://bg3.wiki/wiki/Honour_Mode), killing a creature with damage from [Sneak Attack](https://bg3.wiki/wiki/Sneak_Attack) as a [reaction](https://bg3.wiki/wiki/Reactions) (regardless of whether it's prompted or automatic) does not trigger this item's invisibility effect. (When not in [Honour Mode](https://bg3.wiki/wiki/Honour_Mode) or when using the [Sneak Attack](https://bg3.wiki/wiki/Sneak_Attack) class action from the hotbar, the effect correctly triggers.)
