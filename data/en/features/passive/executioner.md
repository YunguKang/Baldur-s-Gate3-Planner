---
id: executioner
title_en: Executioner
section: features/passive
source_url: https://bg3.wiki/wiki/Executioner
source_revision: 432524
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Critical_CriticalExecution_Passive
properties:
  _: 'Recharge: Long rest'
---

# Executioner

**Executioner** is a passive feature that lets the wearer critical hit the next target after getting a kill.

## Description

When you kill a creature, your next [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) will be a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit). Once spent, this effect refreshes after a [Long Rest](https://bg3.wiki/wiki/Long_Rest).

## Properties

- **Details**

- Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest)

## Technical details

UID

`MAG_Critical_CriticalExecution_Passive`

Property flags: OncePerLongRest

## Condition: Executioner

**[Executioner](https://bg3.wiki/wiki/Executioner_(condition))**

- Spurred on by bloodlust. Next [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) will be a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit).

## How to learn

Granted by the equipment:

- [Killer's Sweetheart](https://bg3.wiki/wiki/Killer%27s_Sweetheart)

## Notes

- After a creature is killed, the Executioner critical hit can be set to 'Ask' or disabled entirely in the [Reactions tab](https://bg3.wiki/wiki/Reactions_tab), allowing it to be saved for later. Using it does not consume a [Reaction resource](https://bg3.wiki/wiki/Resources#Reaction).
- The automatic critical hit from Executioner can be applied to every target hit by a single AOE attack, such as [Whirlwind Attack](https://bg3.wiki/wiki/Whirlwind_Attack) or [Razor Gale](https://bg3.wiki/wiki/Razor_Gale).

## Bugs

- Despite the tooltip suggesting otherwise, Executioner only applies to *[weapon](https://bg3.wiki/wiki/Weapon)* attack rolls.
- When using weapon specific abilities that impose a [saving throw](https://bg3.wiki/wiki/Saving_throws) such as [Pushing Attack (Melee)](https://bg3.wiki/wiki/Pushing_Attack_(Melee)) and [Lacerate](https://bg3.wiki/wiki/Lacerate), **Executioner** attempts to apply its 'Natural 20' effect to the *enemy's* saving throw as well as the character's attack. This creates a risk of wasting the [Executioner](https://bg3.wiki/wiki/Executioner_(condition)) condition to help the enemy.
- If the Executioner reaction is set to 'Automatic': the game forces the character's attack roll to a 20 (a Critical Hit) but *also* forces the target’s *Saving Throw* to a 20. This grants the enemy a high probability of resisting the secondary effect (e.g., they take the damage but are not pushed).
  - If the Executioner reaction is set to 'Ask': The game triggers two separate prompts:
    - *First Prompt*: asks to turn the character's attack roll into a 20. (Recommend: *Yes*)
    - *Second Prompt:* asks to turn the enemy's *Saving Throw* into a 20. (Recommend: *No*)
      - If the character accepts the second prompt, the [Executioner](https://bg3.wiki/wiki/Executioner_(condition)) condition is consumed, and the enemy receives a large bonus to their save.
  - Note: While *Saving Throws* do not technically 'critically succeed' on a 20, the high roll often results in the enemy resisting the effect.
- **Wasted Charges**: due to a scripting error, [Executioner](https://bg3.wiki/wiki/Executioner_(condition)) fails to check if the attacking character has already rolled a Natural 20 normally. If the character lands a critical hit on their own, the reaction can still trigger (and be consumed) if they either *accept* the reaction prompt *or* have it set to 'Automatic'.
