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

**Redirect Attack** is a [Way of the Drunken Master](https://bg3.wiki/wiki/Way_of_the_Drunken_Master) monk reaction/passive feature that allows the monk to make an unarmed riposte against their attacker.

## Description

When a creature misses you with a melee attack, you can spend 1 [Ki Point](https://bg3.wiki/wiki/Ki_Point) as a [reaction](https://bg3.wiki/wiki/Reaction) to make an unarmed attack against the attacker.

## Technical details

UID

`RedirectAttack_Unlock`

Property flags: Highlighted

## Reaction: Redirect Attack

Redirect Attack (Reaction + Ki Point)

When a creature misses you with a melee attack, spend 1 [Ki Point](https://bg3.wiki/wiki/Ki_Point) as a [reaction](https://bg3.wiki/wiki/Reaction) to make an unarmed attack against the attacker.

- Targets: Attacking enemy
- Ask
- UID `Interrupt_RedirectAttack`

## How to learn

Classes:

- Class level 6: [Way of the Drunken Master](https://bg3.wiki/wiki/Way_of_the_Drunken_Master)

## Notes

- This ability's name is misleading: in the D&D 5e ruleset, it generates an attack against a different enemy, but the game implements it as a counterattack against the original attacker, similar to the [Riposte](https://bg3.wiki/wiki/Riposte) manoeuvre, but using an [Unarmed Strike (Monk)](https://bg3.wiki/wiki/Unarmed_Strike_(Monk)).
- Like Riposte, Redirect Attack only triggers from melee attacks (including melee spell attacks) made from within 2 m (7 ft). This is slightly longer than the normal weapon range of 1.5 m (5 ft) but shorter than the 2.5 m (8 ft) range of [Extra Reach](https://bg3.wiki/wiki/Extra_Reach) weapons, so it cannot counter attacks made at full range from [pikes](https://bg3.wiki/wiki/Pikes) and similar weapons.
- Despite its similarities with Riposte, Redirect Attack inherits code from [Instinctive Charm](https://bg3.wiki/wiki/Instinctive_Charm), which results in the following behaviours:
  - It can counterattack [invisible](https://bg3.wiki/wiki/Invisible) enemies.
  - It can be used while the monk is [Blinded](https://bg3.wiki/wiki/Blinded).
  - It can counter attackers that are not enemies.
  - It [counterspells](https://bg3.wiki/wiki/Counterspell) the attacker's spell. As it is triggered by a melee spell attack that continues to run after the miss, [Vampiric Touch](https://bg3.wiki/wiki/Vampiric_Touch) is probably the only practical case.
