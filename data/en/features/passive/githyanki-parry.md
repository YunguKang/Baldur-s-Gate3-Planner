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

> See also: [Parry](https://bg3.wiki/wiki/Parry) and [Supreme Githyanki Parry](https://bg3.wiki/wiki/Supreme_Githyanki_Parry)

**Githyanki Parry** is an NPC-exclusive passive feature and reaction that allows [githyanki](https://bg3.wiki/wiki/Githyanki) warriors to parry attacks with their greatswords, reducing incoming damage by 10.

## Description

Parry unarmed and weapon attacks to reduce their damage by 10.

You must be wielding a [Greatsword](https://bg3.wiki/wiki/Greatswords) and you can't be [Incapacitated](https://bg3.wiki/wiki/SG_Incapacitated), [Blinded](https://bg3.wiki/wiki/SG_Blinded)*[See Notes]*, or [Restrained](https://bg3.wiki/wiki/SG_Restrained).

## Properties

- **Details**
  - Cost: [Reaction](https://bg3.wiki/wiki/Resources#Reaction)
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

**[Ready to Parry](https://bg3.wiki/wiki/Ready_to_Parry)**

Duration: 1 turn

- The [Githyanki](https://bg3.wiki/wiki/Githyanki) stands ready to parry the next weapon attack, reducing its incoming damage by 10.
- The Githyanki can parry an attack as long as they have a [Reaction](https://bg3.wiki/wiki/Resources#Reaction), they wield a [greatsword](https://bg3.wiki/wiki/Greatswords), and they aren't [Blinded](https://bg3.wiki/wiki/Blinded), [Incapacitated](https://bg3.wiki/wiki/Incapacitated_(condition)) or [Restrained](https://bg3.wiki/wiki/Restrained_(condition)).

## Condition: Parried

**[Parried](https://bg3.wiki/wiki/Parried)**

Duration: 1 turn

- Already Parried this turn and has to recover before Parrying again.

## How to learn

Used by creatures:

- [Baretha](https://bg3.wiki/wiki/Baretha), [Bradi'ith](https://bg3.wiki/wiki/Bradi%27ith), [Brelal'reth](https://bg3.wiki/wiki/Brelal%27reth), [Ch'guth](https://bg3.wiki/wiki/Ch%27guth), [Dor'il](https://bg3.wiki/wiki/Dor%27il), [Ith'dul](https://bg3.wiki/wiki/Ith%27dul), [Khunaruth](https://bg3.wiki/wiki/Khunaruth), [Ma'aryk](https://bg3.wiki/wiki/Ma%27aryk), [Ma'athal](https://bg3.wiki/wiki/Ma%27athal), [Ni'ima](https://bg3.wiki/wiki/Ni%27ima), [Qen](https://bg3.wiki/wiki/Qen), [Teth'ka](https://bg3.wiki/wiki/Teth%27ka), [Therezzyn](https://bg3.wiki/wiki/Therezzyn), [Vu'un](https://bg3.wiki/wiki/Vu%27un), [W'wargaz](https://bg3.wiki/wiki/W%27wargaz), [Xon'ar'as](https://bg3.wiki/wiki/Xon%27ar%27as), [Yr'rk](https://bg3.wiki/wiki/Yr%27rk)

## Notes

- This feature is only available to githyanki NPCs.
- The in-game description has the requirement that the NPC must "see the attacker" which actually means that it can't be [blinded](https://bg3.wiki/wiki/SG_Blinded). Githyanki Parry works against characters which are [hidden](https://bg3.wiki/wiki/Hide).
- At higher difficulty settings, [Veteran Warriors](https://bg3.wiki/wiki/Veteran_Warrior) will instead have [Supreme Githyanki Parry](https://bg3.wiki/wiki/Supreme_Githyanki_Parry).
