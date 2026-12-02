---
id: intense-adamantine-backlash
title_en: Intense Adamantine Backlash
section: features/passive
source_url: https://bg3.wiki/wiki/Intense_Adamantine_Backlash
source_revision: 438449
source_lastmod: '2026-11-28T13:22:38Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_MeleeDebuff_AttackDebuff2_OnDamaged_Passive
---

# Intense Adamantine Backlash

**Intense Adamantine Backlash** is a passive feature that can cause melee attackers to be sent [Reeling](https://bg3.wiki/wiki/Reeling).

## Description

When a melee attack hits you, the Attacker is sent [Reeling](https://bg3.wiki/wiki/Reeling) for 3 turns.

Reeling creatures have a -1 penalty to [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls) for every turn remaining.

## Technical details

UID

`MAG_MeleeDebuff_AttackDebuff2_OnDamaged_Passive`

Stats functor context: `OnDamaged`

## Condition: Reeling

**[Reeling](https://bg3.wiki/wiki/Reeling)**

Duration: 3 turns

- Recovering from receiving a terrible blow or hitting a strong metal. Has a -1 penalty to [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls) for every turn remaining.
- Reeling has a maximum Duration: 10 turns.

## How to learn

Granted by the equipment:

- [Adamantine Splint Armour](https://bg3.wiki/wiki/Adamantine_Splint_Armour)

Used by creatures:

- [Grym](https://bg3.wiki/wiki/Grym)

## Notes

- The [Reeling](https://bg3.wiki/wiki/Reeling) condition clears when the reeling creature makes any attack roll, regardless of target or success.

## Bugs

- If the attacking creature is already reeling, the attack clears the condition, but it is not reapplied.

## Brief preview

If melee attack hits you, the Attacker is sent [Reeling](https://bg3.wiki/wiki/Reeling_(condition)) for 3 turns.
