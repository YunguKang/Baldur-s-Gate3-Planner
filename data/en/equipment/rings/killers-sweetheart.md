---
id: killers-sweetheart
title_en: Killer's Sweetheart
section: equipment/rings
source_url: https://bg3.wiki/wiki/Killer's_Sweetheart
source_revision: 420126
source_lastmod: '2026-10-27T22:14:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Rings
- Very rare items
uids:
- MAG_Critical_CriticalExecution_Ring
- 2f2d4bf3-6a14-43f5-81fe-e14aa9871215
- MAG_Critical_CriticalExecution_Ring
---

# Killer's Sweetheart

Killer's Sweetheart is a very rare [Ring](https://bg3.wiki/wiki/Rings) that makes the wearer's next [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) a critical hit after killing a creature, once per Long Rest.

Though the ring is highly polished, darkened slivers of blood still cling to small scrapes and corners.

## Properties

- [Rings](https://bg3.wiki/wiki/Rings)
- Rarity: Very rare
- Weight: 0.05 kg (0.1 lb)
- Price: 140 gp
- UID `MAG_Critical_CriticalExecution_Ring` UUID `2f2d4bf3-6a14-43f5-81fe-e14aa9871215` Stats `MAG_Critical_CriticalExecution_Ring`

### Special

The wearer of this item gains:

- **[Executioner](https://bg3.wiki/wiki/Executioner)**: When you kill a creature, your next [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) will be a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit). Once spent, this effect refreshes after a [Long Rest](https://bg3.wiki/wiki/Long_Rest).

## Where to find

- [Gauntlet of Shar](https://bg3.wiki/wiki/Gauntlet_of_Shar) X: -833 Y: -729: On the ground where the shadow copy appearing next to the Brazier is defeated in the [Self-Same Trial](https://bg3.wiki/wiki/Self-Same_Trial)

## Notes

*Notes included from [Executioner](https://bg3.wiki/wiki/Executioner):*

- After a creature is killed, the Executioner critical hit can be set to 'Ask' or disabled entirely in the [Reactions tab](https://bg3.wiki/wiki/Reactions_tab), allowing it to be saved for later. Using it does not consume a [Reaction resource](https://bg3.wiki/wiki/Resources#Reaction).
- The automatic critical hit from Executioner can be applied to every target hit by a single AOE attack, such as [Whirlwind Attack](https://bg3.wiki/wiki/Whirlwind_Attack) or [Razor Gale](https://bg3.wiki/wiki/Razor_Gale).

## Bugs

*Bugs included from [Executioner](https://bg3.wiki/wiki/Executioner):*

- Despite the tooltip suggesting otherwise, Executioner only applies to *[weapon](https://bg3.wiki/wiki/Weapon)* attack rolls.
- When using weapon specific abilities that impose a [saving throw](https://bg3.wiki/wiki/Saving_throws) such as [Pushing Attack (Melee)](https://bg3.wiki/wiki/Pushing_Attack_(Melee)) and [Lacerate](https://bg3.wiki/wiki/Lacerate), **Executioner** attempts to apply its 'Natural 20' effect to the *enemy's* saving throw as well as the character's attack. This creates a risk of wasting the [Executioner](https://bg3.wiki/wiki/Executioner_(condition)) condition to help the enemy.
- If the Executioner reaction is set to 'Automatic': the game forces the character's attack roll to a 20 (a Critical Hit) but *also* forces the target’s *Saving Throw* to a 20. This grants the enemy a high probability of resisting the secondary effect (e.g., they take the damage but are not pushed).
  - If the Executioner reaction is set to 'Ask': The game triggers two separate prompts:
    - *First Prompt*: asks to turn the character's attack roll into a 20. (Recommend: *Yes*)
    - *Second Prompt:* asks to turn the enemy's *Saving Throw* into a 20. (Recommend: *No*)
      - If the character accepts the second prompt, the [Executioner](https://bg3.wiki/wiki/Executioner_(condition)) condition is consumed, and the enemy receives a large bonus to their save.
  - Note: While *Saving Throws* do not technically 'critically succeed' on a 20, the high roll often results in the enemy resisting the effect.
- **Wasted Charges**: due to a scripting error, [Executioner](https://bg3.wiki/wiki/Executioner_(condition)) fails to check if the attacking character has already rolled a Natural 20 normally. If the character lands a critical hit on their own, the reaction can still trigger (and be consumed) if they either *accept* the reaction prompt *or* have it set to 'Automatic'.
