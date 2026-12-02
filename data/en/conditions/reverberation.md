---
id: reverberation
title_en: Reverberation
section: conditions
source_url: https://bg3.wiki/wiki/Reverberation
source_revision: 445218
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Damage Rider As Source
- No status groups
- No tick type
- Has stack type
- No stack priority
- Has status properties
- Bugs
- Conditions
- Constitution saving throws
uids:
- MAG_THUNDER_REVERBERATION
- MAG_THUNDER_REVERBERATION
---

# Reverberation

> This article is about the condition. For items that grant or interact with it, see [Reverberation set](https://bg3.wiki/wiki/Reverberation_set).

|  | This topic has a [community guide](https://bg3.wiki/wiki/Guide:Reverberation). |
|---|---|

**Reverberation**

- Affected entity has a -1 penalty to [Strength](https://bg3.wiki/wiki/Strength), [Dexterity](https://bg3.wiki/wiki/Dexterity), and [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) per remaining turn.

- When the entity has 5 or more turns of Reverberation, it takes 1d4 [Thunder](https://bg3.wiki/wiki/Thunder)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage and must succeed a [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 10 [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or fall [Prone](https://bg3.wiki/wiki/Prone). The condition is removed afterward.

- Creatures [Immune](https://bg3.wiki/wiki/Damage_Types#Immunity) to [Thunder](https://bg3.wiki/wiki/Thunder) damage can't receive Reverberation.

## Technical details

UID

`MAG_THUNDER_REVERBERATION`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `MAG_THUNDER_REVERBERATION`

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): start of turn

[If already applied](https://bg3.wiki/wiki/Conditions#Stack_type): add to duration

[More properties](https://bg3.wiki/wiki/Status_properties): [MultiplyEffectsByDuration](https://bg3.wiki/wiki/Status_properties/MultiplyEffectsByDuration)

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 10)

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## Notes

- Since the penalty to Constitution saving throws is also applied to the saving throw against being knocked [Prone](https://bg3.wiki/wiki/Prone) after stacking 5 turns of Reverberation, the DC for this saving throw is effectively 15.

## Bugs

- Despite the description, no such mechanics exist to prevent Thunder-immune creatures from receiving Reverberation.
- In real-time mode, none of the effects described for applying 5 or more turns occur but the duration is still capped at 5 turns.
- If the saving throw against [Prone](https://bg3.wiki/wiki/Prone) triggers a reaction that requires player confirmation, the Prone condition will not be applied. This occurs regardless of the saving throw's outcome or whether the player chooses to use the reaction, and the roll itself will not appear in the Combat Log. Furthermore, if the saving throw is triggered by multiple sources of Reverberation simultaneously, the game may issue multiple consecutive reaction prompts. When this happens, the text normally identifying the involved entities will be missing from the prompts.

## Sources of Reverberation

- [Rumbling with Kereska's Thunder](https://bg3.wiki/wiki/Rumbling_with_Kereska%27s_Thunder)
- [Arcane Echomalefaction](https://bg3.wiki/wiki/Arcane_Echomalefaction)
- [Crackling Resonance](https://bg3.wiki/wiki/Crackling_Resonance)
- [Thunderous Conversion](https://bg3.wiki/wiki/Thunderous_Conversion)
