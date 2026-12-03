---
id: absolutes-bane
title_en: Absolute's Bane
section: features/passive
source_url: https://bg3.wiki/wiki/Absolute's_Bane
source_revision: 449142
source_lastmod: '2026-11-28T13:26:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- DEN_RaidingParty_GoblinCaptain_Gloves_Passive
---

# Absolute's Bane

**Absolute's Bane** is a passive feature that penalises the user's targets with [Bane](../../conditions/bane-condition.md) for 2 turns when you hit them with a weapon attack (melee or ranged).

## Description

On a hit with a weapon attack, possibly inflict a **-1d4** penalty to the target's [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md).

## Technical details

UID

`DEN_RaidingParty_GoblinCaptain_Gloves_Passive`

Stats functor context: `OnDamage`

## Condition: Bane

**[Bane](../../conditions/bane-condition.md)**

Duration: 2 turns

[CHA](../../core-rules/abilities/charisma.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 11)

- Has a **-1d4** penalty to [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Granted by the equipment:

- [Gloves of Power](../../equipment/handwear/gloves-of-power.md)

Used by creatures:

- [Za'krug](../../creatures/zakrug.md)

## Notes

- If the wearer does not have the [Brand of the Absolute](brand-of-the-absolute.md), Absolute's Bane does not activate, even if it shows under *Notable Features* on a character sheet.
- The Bane effect applies on a hit from a melee or ranged weapon.
- Though not stated as such, the passive applies the [Bane](../../conditions/bane-condition.md) condition and thus does not stack with itself or other sources of Bane, such as the [Bane](../../spells/level-1/bane-spell.md) spell.

## Bugs

- The Bane effect does not activate when the wearer is [disguised](../../spells/level-1/disguise-self.md), even if it shows under *Notable Features* on a character sheet.
- The Bane effect's saving throw does not appear in the combat log, nor do reactions like [Portent Die](../actions/portent-die.md) trigger.
