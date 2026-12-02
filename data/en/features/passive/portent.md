---
id: portent
title_en: Portent
section: features/passive
source_url: https://bg3.wiki/wiki/Portent
source_revision: 439118
source_lastmod: '2026-11-28T13:22:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- Portent
- Interrupt_Portent_1
---

# Portent

**Portent** is a level 2 [Divination School](../../classes/subclasses/divination-school.md) Wizard passive feature. After completing a long rest, the character gains two random Portent Dice that can be spent as a [Reaction](../../core-rules/resources.md) to replace an attack roll or saving throw made within range.

## Description

Your dreams grant you glimpses that let you influence the future.

After each [Long Rest](../../core-rules/resting.md), the user gains two random Portent Dice. During the day, they can use their reaction to change the die of an [Attack Roll](../../core-rules/attacks.md) or [Saving Throw](../../core-rules/saving-throws.md) rolled near them to one of their Portent Dice.

Each Portent Die can only be used once; unused Portent Dice are lost at the end of the day.

- Portent can only change a die in the favour of the caster and their allies.
  - Attack rolls can only be changed from a miss to a hit for allies, and from a hit to a miss for enemies.
  - Saving throws can only be changed from a fail to a success on allies, and from a success to a fail on enemies.

- Portent counts creatures marked yellow as allies.
  - This means if the user initiates combat by attacking an enemy marked as yellow, the user *cannot* change the target's saving throw from succeeding to failing, only the opposite. Be careful, as the game may prompt for this.

- Portent ignores most saving throws not built into actions; see [Events ignored by reactions](../../core-rules/reactions.md) for exceptions one can use with Portent.

## Technical details

UID

`Portent`

Property flags: Highlighted

## Reaction: Portent Die

[Portent Die](https://bg3.wiki/wiki/Portent_Die)

Change the die of a nearby [Attack Roll](../../core-rules/attacks.md) or [Saving Throw](../../core-rules/saving-throws.md) to the portent die.

Bonuses and penalties will still be added to the number. You regain your Portent Dice when you take a [Long Rest](../../core-rules/resting.md).

- Recharge: [Long rest](../../core-rules/resting.md)
- Ask
- UID `Interrupt_Portent_1`

## How to learn

Classes:

- Class level 2: [Divination School](../../classes/subclasses/divination-school.md)

## Notes

- The available Portent Dice and their values appear on the reactions tab of the user's spellbook, and over the hotbar on the right side.
- Spending a Portent Die is done *as* a reaction, but does not *consume* a [Reaction](../../core-rules/resources.md).
- The value shown in the reaction window shows the current roll *including* modifiers, but Portent Dice replace the value *before* modifiers. This is why the reaction window may say something like "Rolled 17, needs 18", but the user can change it to a 15 and still succeed because they have a bonus of +3. In the reaction window, the user can hover over the number to see what they rolled, and what the modifiers are.
- Portent only needs either the target or source of the roll to be within range (18 m / 60 ft) - it does not require line-of-sight.
- Portent Die can cause an attack to become a [critical hit](../../core-rules/critical-hit.md) if its value is in the user's critical hit range.
- The user can [long rest](../../core-rules/resting.md) or [partial rest](https://bg3.wiki/wiki/Partial_rest) to replace their portent dice with a new full set.
- [Expert Divination](expert-divination.md) provides one extra portent die each long rest. It also generates [Prophecies](https://bg3.wiki/wiki/Prophecy) capable to refresh each spent dice. This means the Divination Wizard can use up to 3 dice per short rest now.
- A wizard cannot normally have repeated value Portent dice; the game engine grants unique dice values after every long rest, though a bug in Prophecy fulfillment contains a known exception (see bug below).
- Enemies with [Legendary Resistance](../../conditions/legendary-resistance.md) that do not need it to initially pass a save will not use it to overpower a Portent reaction to the same save.

## Bugs

- Portent does not trigger in the following situations:
  - An ally's attack misses due to rolling a natural 1 but the (modified) roll meets or exceeds the target's AC
  - An ally's attack misses and the Portent roll, if used, would be under the target's AC yet would [critically hit](../../core-rules/critical-hit.md) due to an expanded critical threshold (for Portent Dice below 20)
  - An enemy critically hits but the roll is under the target's AC
  - An enemy save succeeds due to [Legendary Resistance](../../conditions/legendary-resistance.md)
- Portent sometimes triggers unnecessarily due to misinterpreting critical hits or misses as non-critical, or wrongly assuming Portent Dice of 1 or 20 automatically fail or succeed a saving throw.
- Divination Wizards can only have one die per value, yet the game only ensures unique values for Portent dice granted after long rests. This means a fulfilled **Prophecy** (achieved outside of resting) might result in no extra die if the Wizard already has a die with the same value. For example, a Wizard with 2 Portent dice has a 10% chance of not getting a new die, while a Wizard with a single die has a 5% chance.
- Casting area spells while not in turn-based mode breaks the regular limits of Divination Wizard abilities:
  - The same Portent die can be used against all enemies. Casting crowd-control spells like [Hypnotic Pattern](../../spells/level-3/hypnotic-pattern.md) before joining combat can easily result in all enemies disabled by forcing a fail on their saving throw by spending a single Portent die.
  - Prophecies activated by dealing some typed damage can be triggered multiple times, resulting in multiple new Portent dice, often overcoming the limit of 3. Example: Casting a [Fireball](../../spells/level-3/fireball.md) with [Lightning Charges](../../conditions/lightning-charges.md) against a group of 5 enemies before joining combat under both [Prophecy: Burn After Reading](https://bg3.wiki/wiki/Prophecy:_Burn_After_Reading) and [Prophecy: Shocking Revelation](https://bg3.wiki/wiki/Prophecy:_Shocking_Revelation) results in up to 10 new Portent dice for the Divination Wizard, as both prophecies will be triggered once per enemy.
- Due to a bug in reaction processing, if Portent forces an enemy to fail a saving throw, a few abilities with multiple requirements have those requirements ignored. This is known to happen with [Piercing Shot](../actions/piercing-shot.md), [Profane Scourge](../actions/profane-scourge.md), and [Slay](https://bg3.wiki/wiki/Slay).
