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

**Scar of the Sirocco** is a passive feature grants a character's attack the potential to apply [Prone](https://bg3.wiki/wiki/Prone) when their [Hit Points](https://bg3.wiki/wiki/Hit_Points) are less than 90%.

## Description

This character's attacks may apply Prone if its hit points are less that 90%.

## Technical details

UID

`Scar_Sirocco_Gur`

Property flags: Highlighted

Stats functor context: `OnDamage`

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 2 turns

[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 14)

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures:

- [Ulma](https://bg3.wiki/wiki/Ulma)

## Bugs

- No saving throw is shown in the combat log for this feature.
