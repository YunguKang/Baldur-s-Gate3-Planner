---
id: scar-of-dark-thirst
title_en: Scar of Dark Thirst
section: features/passive
source_url: https://bg3.wiki/wiki/Scar_of_Dark_Thirst
source_revision: 433069
source_lastmod: '2026-11-28T13:26:50Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Bugs
- Passive features
uids:
- Scar_Thirst_Gur
---

# Scar of Dark Thirst

**Scar of Dark Thirst** is a passive feature that applies bleeding on hit if character is below %90 HP. It is only available to NPCs.

## Description

This character's [attacks](../../core-rules/attacks.md) may apply Bleeding if its HP are less than 90%.

## Technical details

UID

`Scar_Thirst_Gur`

Property flags: Highlighted

Stats functor context: `OnAttack`

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## How to learn

Used by creatures:

- [Godfrey Mordels](../../creatures/godfrey-mordels.md), [Gur Hunter Warrior (Handaxe)](../../creatures/gur-hunter-warrior-handaxe.md)

## Bugs

- This passive can cause Godfrey Mordels to start Bleeding when he uses an action that targets himself, such as [Dash](../actions/dash.md), once his healthpoints are less than 90%.
- No saving throw is shown in the combat log for this feature.
