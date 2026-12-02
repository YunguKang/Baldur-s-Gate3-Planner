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

**The Scourge Mistress' Bane** is a passive feature that can apply [Bane](https://bg3.wiki/wiki/Bane_(condition)) but will hurt the wielder if they are too healthy.

## Description

Chance to inflict upon the target a 1d4 penalty to [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw). If the attacker still has 50% or more [hit points](https://bg3.wiki/wiki/Hit_Points), they take 1d6 [Piercing](https://bg3.wiki/wiki/Piercing) themselves.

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

**[Bane](https://bg3.wiki/wiki/Bane_(condition))**

Duration: 2 turns

- Has a **-1d4** penalty to [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).

## How to learn

Granted by the weapons:

- [Ritual Axe](https://bg3.wiki/wiki/Ritual_Axe)

## Notes

- The [Bane](https://bg3.wiki/wiki/Bane_(condition)) condition applied by this weapon is the same as the [Bane](https://bg3.wiki/wiki/Bane_(spell)) spell and does not stack.
- Because of the bug listed below, the Battle Master Fighter's [Sweeping Attack](https://bg3.wiki/wiki/Sweeping_Attack) applies this debuff to every target within the cone's area of effect, hit or miss.
- Many situations increase the self-damage dealt by this passive feature:
  - The [Savage Attacker](https://bg3.wiki/wiki/Savage_Attacker) feat results in secondary damage being re-rolled higher.
  - A critical hit with this axe doubles the self-damage.
  - Some damage riders such as [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges), radiant damage from the [Callous Glow Ring](https://bg3.wiki/wiki/Callous_Glow_Ring) and [Psionic Overload](https://bg3.wiki/wiki/Psionic_Overload) increase the self-damage.
- Effects which reduce incoming piercing damage reduce the self-inflicted damage.
  - However, as the self-damage is classified as magical, [Heavy Armour Master](https://bg3.wiki/wiki/Heavy_Armour_Master) damage reduction does not apply.
- If at 50% health or higher, the wielder suffers self-damage even if the target dies from the axe blow.

## Bugs

- While the item description says 'chance,' [Bane](https://bg3.wiki/wiki/Bane_(spell)) is always inflicted on a hit.
- If the wielder of this axe is at 50% health or higher and they use [Non-Lethal Damage](https://bg3.wiki/wiki/Non-Lethal_Damage) to knock out an enemy with it, they will also be knocked out, even if at full HP.
