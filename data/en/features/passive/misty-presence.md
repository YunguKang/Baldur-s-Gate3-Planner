---
id: misty-presence
title_en: Misty Presence
section: features/passive
source_url: https://bg3.wiki/wiki/Misty_Presence
source_revision: 438177
source_lastmod: '2026-11-28T13:26:43Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- MistyEscape_ShadarKai_GloomWeaver
properties:
  Details: 'Cost: Reaction'
---

# Misty Presence

**Misty Presence** is a passive feature that protects the user by turning invisible.

## Description

After taking damage this character may turn [Invisible](https://bg3.wiki/wiki/Gloomweave).

## Properties

- **Details**: Cost: [Reaction](https://bg3.wiki/wiki/Resources#Reaction)

## Technical details

UID

`MistyEscape_ShadarKai_GloomWeaver`

Property flags: Highlighted

Stats functor context: `OnDamaged`

## How to learn

Used by creatures:

- [He Who Was](https://bg3.wiki/wiki/He_Who_Was)

## Bugs

- Due to a coding error, this passive does not correctly cast [Invisibility](https://bg3.wiki/wiki/Invisibility_(He_Who_Was)) on He Who Was and interrupts multi-hit attacks. Additionally, this passive is supposed to cost He Who Was a reaction point to trigger, but costs *the attacker* a reaction point instead.

## Brief preview

After taking damage, turn [Invisible](https://bg3.wiki/wiki/Gloomweave_(condition)).
