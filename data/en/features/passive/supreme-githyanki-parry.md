---
id: supreme-githyanki-parry
title_en: Supreme Githyanki Parry
section: features/passive
source_url: https://bg3.wiki/wiki/Supreme_Githyanki_Parry
source_revision: 445107
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Passive features
uids:
- Parry_Githyanki_Supreme
- Interrupt_GithyankiParry_Supreme
properties:
  _: 'Recharge: Per turn'
---

# Supreme Githyanki Parry

> See also: [Parry](parry.md) and [Githyanki Parry](githyanki-parry.md)

**Supreme Githyanki Parry** is an NPC-exclusive passive feature and reaction that allows [githyanki](../../races/githyanki.md) warriors to parry attacks with their greatswords, reducing incoming damage by 20.

## Description

Parry unarmed and weapon attacks to reduce their damage by 20.

You must be wielding a [Greatsword](../../equipment/other/greatswords.md) and you can't be [Incapacitated](../../conditions/technical/incapacitated-status-group.md), [Blinded](../../conditions/technical/blinded-status-group.md)*[See Notes]*, or [Restrained](../../conditions/technical/restrained-status-group.md).

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`Parry_Githyanki_Supreme`

Property flags: Highlighted, OncePerTurn

Stats functor context: `OnAttacked`

## Reaction: Supreme Githyanki Parry

Supreme Githyanki Parry (Reaction)

Parry unarmed and weapon attacks to reduce their damage by 20.

You must be wielding a Greatsword, see the attacker, and you can't be Incapacitated or Restrained.

- UID `Interrupt_GithyankiParry_Supreme`

## Condition: Ready to Parry (supreme)

**[Ready to Parry](../../conditions/ready-to-parry-supreme.md)**

Duration: 1 turn

- The [Githyanki](../../races/githyanki.md) stands ready to parry the next weapon attack, reducing its incoming damage by 20.
- The Githyanki can parry an attack as long as they have a [Reaction](../../core-rules/resources.md), they wield a [greatsword](../../equipment/other/greatswords.md), and they aren't [Blinded](../../conditions/blinded.md), [Incapacitated](../../conditions/incapacitated-condition.md) or [Restrained](../../conditions/restrained.md).

## Condition: Parried

**[Parried](../../conditions/parried.md)**

Duration: 1 turn

- Already [Parried](githyanki-parry.md) this turn and has to recover before Parrying again.

## How to learn

Used by creatures:

- [Bradi'ith](../../creatures/bradiith.md), [Har'rak](../../creatures/harrak.md), [Ma'athal](../../creatures/maathal.md), [Voss](../../creatures/voss.md)

## Notes

- This feature is only available to certain githyanki NPCs.
- The in-game description has the requirement that the NPC must "see the attacker" which actually means that it can't be [blinded](../../conditions/technical/blinded-status-group.md). Supreme Githyanki Parry works against characters which are [hidden](../actions/hide.md).
- At lower difficulty levels, [Veteran Warriors](../../creatures/veteran-warrior.md) will instead have the basic [Githyanki Parry](githyanki-parry.md)Unknown action.
