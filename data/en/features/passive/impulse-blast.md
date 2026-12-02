---
id: impulse-blast
title_en: Impulse Blast
section: features/passive
source_url: https://bg3.wiki/wiki/Impulse_Blast
source_revision: 432685
source_lastmod: '2026-11-28T13:23:45Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- UND_DuergarRaft_Hammer_Passive
---

# Impulse Blast

**Impulse Blast** is a passive feature that sends a shockwave when its wielder kills a creature or lands a critical hit.

## Description

Knocks nearby creatures [Prone](https://bg3.wiki/wiki/Prone) after killing a target or landing a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit).

## Technical details

UID

`UND_DuergarRaft_Hammer_Passive`

Stats functor context: `OnDamage`

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 2 turns

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 14)

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Granted by the weapons:

- [Intransigent Warhammer](https://bg3.wiki/wiki/Intransigent_Warhammer)

## Notes

- Impulse Blast only activates on attacks made with the [Intransigent Warhammer](https://bg3.wiki/wiki/Intransigent_Warhammer).
- Only enemies are affected by the blast.

## Bugs

- Despite suggesting it automatically knocks nearby enemies prone, Impulse Blast has a hidden [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 14 [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw).
