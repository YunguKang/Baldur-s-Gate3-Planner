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

**Instinctive Charm** is an [Enchantment School](../../classes/subclasses/enchantment-school.md) wizard passive feature and reaction that charms an attacker, interrupting and preventing the attack. If the target succeeds the [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md), it cannot be affected again until after a [Long Rest](../../core-rules/resting.md).

## Description

[Charm](../../conditions/charmed.md) an enemy attacking you. They will attack a new target if possible as a [Reaction](../../core-rules/resources.md).*[See Notes]*

## Properties

- **Details**: Cost: [Reaction](../../core-rules/resources.md)

## Technical details

UID

`InstinctiveCharm`

Property flags: Highlighted

## Reaction: Instinctive Charm

Instinctive Charm (Reaction)

[Charm](../../conditions/charmed.md) an enemy attacking you. They will attack a new target if possible.

- Targets: An enemy
- Ask
- UID `Interrupt_InstinctiveCharm`

## Condition: Charmed

**[Charmed](../../conditions/charmed.md)**

Duration: 1 turn

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Cannot attack the spellcaster. The spellcaster has [Advantage](../../core-rules/advantage.md) on [Charisma](../../core-rules/abilities/charisma.md) [Checks](../../core-rules/abilities.md) in dialogue.

## Condition: Instinctive Charm: Unaffected

**[Instinctive Charm: Unaffected](https://bg3.wiki/wiki/Instinctive_Charm:_Unaffected)**

Duration: Until [long rest](../../core-rules/resting.md)

- Cannot be affected by Instinctive Charm until after a [Long Rest](../../core-rules/resting.md).

## How to learn

Classes:

- Class level 6: [Enchantment School](../../classes/subclasses/enchantment-school.md)

## Notes

- As a general rule, creatures have [Advantage](../../core-rules/advantage.md) on saving throws versus charm effects from enemies they are in active combat with. As a result, the saving throw for this action will always be rolled at advantage.
- The way this reaction works is as follows:
  - An attacker targets the Enchantment wizard with any [Attack Roll](../../core-rules/attacks.md). This includes weapon, spell, and unarmed attack rolls.
  - The Enchantment wizard triggers Instinctive Charm as a reaction before the attack is performed.
  - On a failed saving throw, an attackers action is interrupted and cancelled. Any resources spent on the attack, including spell slots in the case of attack roll spells, are also lost.
  - The attacker becomes [Charmed](../../conditions/charmed.md) by the Enchantment wizard for 1 turn.
  - The attacker is then given an [Extra Attack](extra-attack.md), even if the attacker normally would not have access to that feature and even if the triggering attack was a spell.
  - This extra attack can be spent freely, but it cannot target the wizard due to the [Charmed](../../conditions/charmed.md) condition. Contrary to the description, using this free attack does not require an [Reaction](../../core-rules/resources.md).
  - On a successful save, the attacker gains the [Instinctive Charm: Unaffected](https://bg3.wiki/wiki/Instinctive_Charm:_Unaffected) condition which lasts indefinitely and the attack is performed as normal. Instinctive Charm can not trigger against attackers with this condition.
- The way Instinctive Charm interrupts enemy attacks is very similar to [Counterspell](../../spells/level-3/counterspell.md) except that it works against attacks targetting the Enchantment wizard. It even uses identical animations, visuals, and sound as Counterspell.
