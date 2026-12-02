---
id: adamantine-backlash
title_en: Adamantine Backlash
section: features/passive
source_url: https://bg3.wiki/wiki/Adamantine_Backlash
source_revision: 432039
source_lastmod: '2026-11-28T13:26:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_MeleeDebuff_AttackDebuff1_OnDamaged_Passive
---

# Adamantine Backlash

**Adamantine Backlash** is a passive feaure that sends a melee attacker reeling after a hit.

## Description

When a melee attack hits you, the attacker is sent [Reeling](../../conditions/reeling.md) for 2 turns.

Reeling creatures have a -1 penalty to [Attack Rolls](../../core-rules/attacks.md) for every turn remaining.

## Technical details

UID

`MAG_MeleeDebuff_AttackDebuff1_OnDamaged_Passive`

Stats functor context: `OnDamaged`

## Condition: Reeling

**[Reeling](../../conditions/reeling.md)**

Duration: 2 turns

- Recovering from receiving a terrible blow or hitting a strong metal. Has a -1 penalty to [Attack Rolls](../../core-rules/attacks.md) for every turn remaining.
- Reeling has a maximum Duration: 10 turns.

## How to learn

Granted by the equipment:

- [Adamantine Scale Mail](../../equipment/armour/adamantine-scale-mail.md)

## Notes

- The [Reeling](../../conditions/reeling.md) condition clears when the reeling creature makes any attack roll, regardless of target or success.

## Bugs

- If the attacking creature is already reeling, the attack clears the condition, but it is not reapplied.
