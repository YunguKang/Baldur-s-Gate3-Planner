---
id: redirect-attack
title_en: Redirect Attack
section: features/passive
source_url: https://bg3.wiki/wiki/Redirect_Attack
source_revision: 434190
source_lastmod: '2026-11-28T13:27:13Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Class features
- Passive features
- Patch 8 content
uids:
- RedirectAttack_Unlock
- Interrupt_RedirectAttack
---

# Redirect Attack

**Redirect Attack** is a [Way of the Drunken Master](../../classes/subclasses/way-of-the-drunken-master.md) monk reaction/passive feature that allows the monk to make an unarmed riposte against their attacker.

## Description

When a creature misses you with a melee attack, you can spend 1 [Ki Point](../other/ki-point.md) as a [reaction](../../core-rules/resources.md) to make an unarmed attack against the attacker.

## Technical details

UID

`RedirectAttack_Unlock`

Property flags: Highlighted

## Reaction: Redirect Attack

Redirect Attack (Reaction + Ki Point)

When a creature misses you with a melee attack, spend 1 [Ki Point](../other/ki-point.md) as a [reaction](../../core-rules/resources.md) to make an unarmed attack against the attacker.

- Targets: Attacking enemy
- Ask
- UID `Interrupt_RedirectAttack`

## How to learn

Classes:

- Class level 6: [Way of the Drunken Master](../../classes/subclasses/way-of-the-drunken-master.md)

## Notes

- This ability's name is misleading: in the D&D 5e ruleset, it generates an attack against a different enemy, but the game implements it as a counterattack against the original attacker, similar to the [Riposte](https://bg3.wiki/wiki/Riposte) manoeuvre, but using an [Unarmed Strike (Monk)](https://bg3.wiki/wiki/Unarmed_Strike_(Monk)).
- Like Riposte, Redirect Attack only triggers from melee attacks (including melee spell attacks) made from within 2 m (7 ft). This is slightly longer than the normal weapon range of 1.5 m (5 ft) but shorter than the 2.5 m (8 ft) range of [Extra Reach](../../equipment/weapon-properties/extra-reach.md) weapons, so it cannot counter attacks made at full range from [pikes](../../equipment/other/pikes.md) and similar weapons.
- Despite its similarities with Riposte, Redirect Attack inherits code from [Instinctive Charm](instinctive-charm.md), which results in the following behaviours:
  - It can counterattack [invisible](../../conditions/invisible.md) enemies.
  - It can be used while the monk is [Blinded](../../conditions/blinded.md).
  - It can counter attackers that are not enemies.
  - It [counterspells](../../spells/level-3/counterspell.md) the attacker's spell. As it is triggered by a melee spell attack that continues to run after the miss, [Vampiric Touch](../../spells/level-3/vampiric-touch.md) is probably the only practical case.
