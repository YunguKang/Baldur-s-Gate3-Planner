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

Once per turn when you kill an enemy, shroud yourself in primeval darkness to become [Invisible](../../conditions/invisible.md) for 2 turns.

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`UNI_DarkUrge_Stealth_Expertise_Passive`

Property flags: OncePerTurn

Stats functor context: `OnDamage`

## Condition: Invisible

**[Invisible](../../conditions/invisible.md)**

Duration: 2 turns

- Has [Advantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and imposes [Disadvantage](../../core-rules/advantage.md) on enemy Attack Rolls.

Invisibility ends early if the invisible entity attacks, casts another spell, interacts with an object, takes an action or bonus action, or is damaged.

## How to learn

Granted by the equipment:

- [The Deathstalker Mantle](../../equipment/cloaks/the-deathstalker-mantle.md)

## Notes

- **The Shadow Itself** only triggers once per turn, and only does so if the character kills an enemy directly while in combat mode. Examples of kills that do not trigger this effect include, but are not limited to:
  - Indirect kills, such as attacking an incendiary barrel that then burns a nearby enemy to death.[*verify*]
  - Killing an opponent by sniper-shot with a bow, out of combat.
  - A creature killed from the wearer's casting of [Cloud of Daggers](../../spells/level-2/cloud-of-daggers.md)
- If a 'homing' weapon such as [Returning Pike](../../equipment/weapons/returning-pike.md) deals the killing blow to an enemy, then the weapon's return animation will cause the invisibility to end early.
- If the Dark Urge is played as origin and either [Alfira](../../creatures/alfira.md) or [Quil](../../creatures/quil-grootslang.md) are killed in camp by another (e.g., [Astarion](../../creatures/astarion.md)) before finishing the Long Rest, conversation options in camp next morning proceed as if the player character killed them, and Sceleritas still meets with them upon their next Long rest, but does not reward the cape.

## Bugs

- There is a bug involving this item with the [Illithid power](../illithid-powers/illithid-powers.md) [Cull the Weak](../illithid-powers/cull-the-weak.md). If the equipping character has **The Shadow Itself** activated and kills a target, the effect does not activate (or immediately gets cancelled).
- In [Honour Mode](../../core-rules/difficulty.md), killing a creature with damage from [Sneak Attack](../../disambiguation/sneak-attack-disambiguation.md) as a [reaction](../../core-rules/reactions.md) (regardless of whether it's prompted or automatic) does not trigger this item's invisibility effect. (When not in [Honour Mode](../../core-rules/difficulty.md) or when using the [Sneak Attack](../../disambiguation/sneak-attack-disambiguation.md) class action from the hotbar, the effect correctly triggers.)
