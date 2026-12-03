---
id: githyanki-parry
title_en: Githyanki Parry
section: features/passive
source_url: https://bg3.wiki/wiki/Githyanki_Parry
source_revision: 448910
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Passive features
uids:
- Parry_Githyanki
- Interrupt_GithyankiParry
properties:
  Details:
  - 'Cost: Reaction'
  - 'Recharge: Per turn'
---

# Githyanki Parry

> See also: [Parry](parry.md) and [Supreme Githyanki Parry](supreme-githyanki-parry.md)

**Githyanki Parry** is an NPC-exclusive passive feature and reaction that allows [githyanki](../../races/githyanki.md) warriors to parry attacks with their greatswords, reducing incoming damage by 10.

## Description

Parry unarmed and weapon attacks to reduce their damage by 10.

You must be wielding a [Greatsword](../../equipment/other/greatswords.md) and you can't be [Incapacitated](../../conditions/technical/incapacitated-status-group.md), [Blinded](../../conditions/technical/blinded-status-group.md)*[See Notes]*, or [Restrained](../../conditions/technical/restrained-status-group.md).

## Properties

- **Details**
  - Cost: [Reaction](../../core-rules/resources.md)
  - Recharge: Per turn

## Technical details

UID

`Parry_Githyanki`

Property flags: Highlighted, OncePerTurn

Stats functor context: `OnAttacked`

## Reaction: Githyanki Parry

Githyanki Parry (Reaction)

Parry unarmed and weapon attacks to reduce their damage by 10.

You must be wielding a Greatsword, see the attacker, and you can't be Incapacitated or Restrained.

- UID `Interrupt_GithyankiParry`

## Condition: Ready To Parry

**[Ready to Parry](../../conditions/ready-to-parry.md)**

Duration: 1 turn

- The [Githyanki](../../races/githyanki.md) stands ready to parry the next weapon attack, reducing its incoming damage by 10.
- The Githyanki can parry an attack as long as they have a [Reaction](../../core-rules/resources.md), they wield a [greatsword](../../equipment/other/greatswords.md), and they aren't [Blinded](../../conditions/blinded.md), [Incapacitated](../../conditions/incapacitated-condition.md) or [Restrained](../../conditions/restrained.md).

## Condition: Parried

**[Parried](../../conditions/parried.md)**

Duration: 1 turn

- Already Parried this turn and has to recover before Parrying again.

## How to learn

Used by creatures:

- [Baretha](../../creatures/baretha.md), [Bradi'ith](../../creatures/bradiith.md), [Brelal'reth](../../creatures/brelalreth.md), [Ch'guth](../../creatures/chguth.md), [Dor'il](../../creatures/doril.md), [Ith'dul](../../creatures/ithdul.md), [Khunaruth](../../creatures/khunaruth.md), [Ma'aryk](../../creatures/maaryk.md), [Ma'athal](../../creatures/maathal.md), [Ni'ima](../../creatures/niima.md), [Qen](../../creatures/qen.md), [Teth'ka](../../creatures/tethka.md), [Therezzyn](../../creatures/therezzyn.md), [Vu'un](../../creatures/vuun.md), [W'wargaz](../../creatures/wwargaz.md), [Xon'ar'as](../../creatures/xonaras.md), [Yr'rk](../../creatures/yrrk.md)

## Notes

- This feature is only available to githyanki NPCs.
- The in-game description has the requirement that the NPC must "see the attacker" which actually means that it can't be [blinded](../../conditions/technical/blinded-status-group.md). Githyanki Parry works against characters which are [hidden](../actions/hide.md).
- At higher difficulty settings, [Veteran Warriors](../../creatures/veteran-warrior.md) will instead have [Supreme Githyanki Parry](supreme-githyanki-parry.md).
