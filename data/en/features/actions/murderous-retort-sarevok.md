---
id: murderous-retort-sarevok
title_en: Murderous Retort (Sarevok)
section: features/actions
source_url: https://bg3.wiki/wiki/Murderous_Retort_(Sarevok)
source_revision: 447338
source_lastmod: '2026-11-24T05:59:19Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Reactions
- Legendary actions
uids:
- Interrupt_LOW_BhaalsRetribution_Melee_Sarevok
- Interrupt_LOW_BhaalsRetribution_Ranged_Sarevok
---

# Murderous Retort (Sarevok)

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

> This article is about the action used by Sarevok Anchev. For the version used by Orin, see [Murderous Retort (Orin)](murderous-retort-orin.md).

**Murderous Retort** is a [Legendary Action](../honour-mode/legendary-actions.md) available to [Sarevok](../../creatures/sarevok-anchev.md) in Honour mode. It allows them to teleport to an attacker and immediately retaliate with an attack once per round. The attack is guaranteed to hit, regardless of [AC](../../core-rules/armour-class.md).[*verify*]

## Description

Immediately strike back at an attacker. If [Deathbringer's Legacy](../../conditions/deathbringers-legacy-condition-sarevok.md) is active, use [Deathbringer's Assault](deathbringer-assault-sarevok.md) instead.

## Technical details

UIDs

`Interrupt_LOW_BhaalsRetribution_Melee_Sarevok`

`Interrupt_LOW_BhaalsRetribution_Ranged_Sarevok`

Version that teleports to a distant attacker

Interrupt Contexts

`OnCastHit`

## How to learn

Granted by conditions:

- [Legendary Action: Murderous Retort](../../conditions/legendary-action-murderous-retort-condition-sarevok.md)

## Notes

- This reaction is triggered when [Sarevok](../../creatures/sarevok-anchev.md) is affected by any hostile action, not merely by attacks.
- While not directly mentioned in the description, Sarevok will first teleport to distant attackers before making the retaliation strike. Additionally, the attack will always land if Dread Pursuit is used to teleport to the attacker.[*verify*]
