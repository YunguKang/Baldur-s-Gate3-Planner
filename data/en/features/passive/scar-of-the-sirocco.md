---
id: scar-of-the-sirocco
title_en: Scar of the Sirocco
section: features/passive
source_url: https://bg3.wiki/wiki/Scar_of_the_Sirocco
source_revision: 433075
source_lastmod: '2026-11-28T13:22:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- Scar_Sirocco_Gur
---

# Scar of the Sirocco

**Scar of the Sirocco** is a passive feature grants a character's attack the potential to apply [Prone](../../conditions/prone.md) when their [Hit Points](../../core-rules/hit-points.md) are less than 90%.

## Description

This character's attacks may apply Prone if its hit points are less that 90%.

## Technical details

UID

`Scar_Sirocco_Gur`

Property flags: Highlighted

Stats functor context: `OnDamage`

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures:

- [Ulma](../../creatures/ulma.md)

## Bugs

- No saving throw is shown in the combat log for this feature.
