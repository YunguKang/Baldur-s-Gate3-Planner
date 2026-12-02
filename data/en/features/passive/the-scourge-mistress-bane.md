---
id: the-scourge-mistress-bane
title_en: The Scourge Mistress' Bane
section: features/passive
source_url: https://bg3.wiki/wiki/The_Scourge_Mistress'_Bane
source_revision: 433339
source_lastmod: '2026-11-28T13:23:45Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- GOB_PainPriest_Axe_Passive
properties:
  _: 'Recharge: Per attack'
---

# The Scourge Mistress' Bane

**The Scourge Mistress' Bane** is a passive feature that can apply [Bane](../../conditions/bane-condition.md) but will hurt the wielder if they are too healthy.

## Description

Chance to inflict upon the target a 1d4 penalty to [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md). If the attacker still has 50% or more [hit points](../../core-rules/hit-points.md), they take 1d6 [Piercing](../../core-rules/damage-types/piercing.md) themselves.

A Baned creature receives a 1d4 penalty to Attack Rolls and Saving Throws.

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`GOB_PainPriest_Axe_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Bane

**[Bane](../../conditions/bane-condition.md)**

Duration: 2 turns

- Has a **-1d4** penalty to [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Granted by the weapons:

- [Ritual Axe](../../equipment/weapons/ritual-axe.md)

## Notes

- The [Bane](../../conditions/bane-condition.md) condition applied by this weapon is the same as the [Bane](../../spells/level-1/bane-spell.md) spell and does not stack.
- Because of the bug listed below, the Battle Master Fighter's [Sweeping Attack](https://bg3.wiki/wiki/Sweeping_Attack) applies this debuff to every target within the cone's area of effect, hit or miss.
- Many situations increase the self-damage dealt by this passive feature:
  - The [Savage Attacker](savage-attacker.md) feat results in secondary damage being re-rolled higher.
  - A critical hit with this axe doubles the self-damage.
  - Some damage riders such as [Lightning Charges](../../conditions/lightning-charges.md), radiant damage from the [Callous Glow Ring](../../equipment/rings/callous-glow-ring.md) and [Psionic Overload](../illithid-powers/psionic-overload.md) increase the self-damage.
- Effects which reduce incoming piercing damage reduce the self-inflicted damage.
  - However, as the self-damage is classified as magical, [Heavy Armour Master](heavy-armour-master.md) damage reduction does not apply.
- If at 50% health or higher, the wielder suffers self-damage even if the target dies from the axe blow.

## Bugs

- While the item description says 'chance,' [Bane](../../spells/level-1/bane-spell.md) is always inflicted on a hit.
- If the wielder of this axe is at 50% health or higher and they use [Non-Lethal Damage](https://bg3.wiki/wiki/Non-Lethal_Damage) to knock out an enemy with it, they will also be knocked out, even if at full HP.
