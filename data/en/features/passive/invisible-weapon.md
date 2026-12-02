---
id: invisible-weapon
title_en: Invisible Weapon
section: features/passive
source_url: https://bg3.wiki/wiki/Invisible_Weapon
source_revision: 432716
source_lastmod: '2026-11-28T13:24:00Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_InvisiblePike_Passive
---

# Invisible Weapon

**Invisible Weapon** is a passive feature that prevents the wielder from being disarmed, until it becomes visible on a missed attack.

## Description

This weapon is [Invisible](../../conditions/invisible-weapon-condition.md) while equipped. It has [Advantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). It loses this property for 2 rounds on a missed [Attack Roll](../../core-rules/attacks.md). The weapon also scores a [critical hit](../../core-rules/critical-hit.md) when rolling a 19.

## Technical details

UID

`MAG_InvisiblePike_Passive`

Stats functor context: `OnAttack`

## Condition: Invisible Weapon

**[Invisible Weapon](../../conditions/invisible-weapon-condition.md)**

- Affected entity can't be disarmed. It has [Advantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). It scores a [critical hit](../../core-rules/critical-hit.md) when rolling a 19.

## How to learn

Granted by the weapons:

- [Unseen Menace](../../equipment/weapons/unseen-menace.md)

## Notes

- Prior to [Patch #6](https://baldursgate3.game/news/patch-6-now-live_108), this feature did not actually prevent disarming.
- Although not explicitly stated, as is with most other [critical threshold reducing items](../../core-rules/critical-hit.md), the critical hit reduction from Unseen Menace stacks with all other sources of increased critical hit range.
- This passive is not applied when the weapon is [Thrown](../actions/throw.md). Consequently, a miss when the weapon is thrown does not render it visible.
