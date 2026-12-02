---
id: instinctive-charm
title_en: Instinctive Charm
section: features/passive
source_url: https://bg3.wiki/wiki/Instinctive_Charm
source_revision: 432711
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Class features
- Passive features
uids:
- InstinctiveCharm
- Interrupt_InstinctiveCharm
properties:
  Details: 'Cost: Reaction'
---

# Instinctive Charm

**Instinctive Charm** is an [Enchantment School](https://bg3.wiki/wiki/Enchantment_School) wizard passive feature and reaction that charms an attacker, interrupting and preventing the attack. If the target succeeds the [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), it cannot be affected again until after a [Long Rest](https://bg3.wiki/wiki/Long_Rest).

## Description

[Charm](https://bg3.wiki/wiki/Charmed) an enemy attacking you. They will attack a new target if possible as a [Reaction](https://bg3.wiki/wiki/Resources#Reaction).*[See Notes]*

## Properties

- **Details**: Cost: [Reaction](https://bg3.wiki/wiki/Resources#Reaction)

## Technical details

UID

`InstinctiveCharm`

Property flags: Highlighted

## Reaction: Instinctive Charm

Instinctive Charm (Reaction)

[Charm](https://bg3.wiki/wiki/Charmed) an enemy attacking you. They will attack a new target if possible.

- Targets: An enemy
- Ask
- UID `Interrupt_InstinctiveCharm`

## Condition: Charmed

**[Charmed](https://bg3.wiki/wiki/Charmed)**

Duration: 1 turn

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Cannot attack the spellcaster. The spellcaster has [Advantage](https://bg3.wiki/wiki/Advantage) on [Charisma](https://bg3.wiki/wiki/Charisma) [Checks](https://bg3.wiki/wiki/Ability_Check) in dialogue.

## Condition: Instinctive Charm: Unaffected

**[Instinctive Charm: Unaffected](https://bg3.wiki/wiki/Instinctive_Charm:_Unaffected)**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- Cannot be affected by Instinctive Charm until after a [Long Rest](https://bg3.wiki/wiki/Long_Rest).

## How to learn

Classes:

- Class level 6: [Enchantment School](https://bg3.wiki/wiki/Enchantment_School)

## Notes

- As a general rule, creatures have [Advantage](https://bg3.wiki/wiki/Advantage) on saving throws versus charm effects from enemies they are in active combat with. As a result, the saving throw for this action will always be rolled at advantage.
- The way this reaction works is as follows:
  - An attacker targets the Enchantment wizard with any [Attack Roll](https://bg3.wiki/wiki/Attack_Roll). This includes weapon, spell, and unarmed attack rolls.
  - The Enchantment wizard triggers Instinctive Charm as a reaction before the attack is performed.
  - On a failed saving throw, an attackers action is interrupted and cancelled. Any resources spent on the attack, including spell slots in the case of attack roll spells, are also lost.
  - The attacker becomes [Charmed](https://bg3.wiki/wiki/Charmed) by the Enchantment wizard for 1 turn.
  - The attacker is then given an [Extra Attack](https://bg3.wiki/wiki/Extra_Attack), even if the attacker normally would not have access to that feature and even if the triggering attack was a spell.
  - This extra attack can be spent freely, but it cannot target the wizard due to the [Charmed](https://bg3.wiki/wiki/Charmed) condition. Contrary to the description, using this free attack does not require an [Reaction](https://bg3.wiki/wiki/Resources#Reaction).
  - On a successful save, the attacker gains the [Instinctive Charm: Unaffected](https://bg3.wiki/wiki/Instinctive_Charm:_Unaffected) condition which lasts indefinitely and the attack is performed as normal. Instinctive Charm can not trigger against attackers with this condition.
- The way Instinctive Charm interrupts enemy attacks is very similar to [Counterspell](https://bg3.wiki/wiki/Counterspell) except that it works against attacks targetting the Enchantment wizard. It even uses identical animations, visuals, and sound as Counterspell.
