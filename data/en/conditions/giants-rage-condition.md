---
id: giants-rage-condition
title_en: Giant's Rage (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Giant's_Rage_(condition)
source_revision: 435552
source_lastmod: '2026-11-28T13:56:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
- Patch 8 content
uids:
- RAGE_GIANT
- SIZE
---

# Giant's Rage (condition)

**Giant's Rage**

- [Raging](https://bg3.wiki/wiki/Rage_(condition)) and increased in [size](https://bg3.wiki/wiki/Size). Deals an additional 2 damage (increased to 3 at barbarian level 9) with melee and improvised weapons,*[See Notes]* and 4 damage (increased to 6 at barbarian level 9) when throwing objects.

- Also has [resistance](https://bg3.wiki/wiki/Resistance) to [Physical](https://bg3.wiki/wiki/Physical) damage and [Advantage](https://bg3.wiki/wiki/Advantage) on Strength [Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).

- Cannot cast or concentrate on [spells](https://bg3.wiki/wiki/Spells).

Rage ends early if the barbarian hasn't attacked an enemy or taken damage since their last turn.

## Technical details

UID

`RAGE_GIANT`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `SIZE`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Rage](https://bg3.wiki/wiki/SG_Rage), [SG_RemoveOnRespec](https://bg3.wiki/wiki/SG_RemoveOnRespec)

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): end of turn

[Stack priority](https://bg3.wiki/wiki/Stack_priority): 99

[More properties](https://bg3.wiki/wiki/Status_properties): [UnavailableInActiveRoll](https://bg3.wiki/wiki/Status_properties/UnavailableInActiveRoll)

## Grants:

- **[End Rage](https://bg3.wiki/wiki/End_Rage) (Bonus Action)**: Use a bonus action to end your Rage.

## Notes

- The damage bonus of 2-3 affects unarmed attacks as well, just as it does for normal [Rage](https://bg3.wiki/wiki/Rage_(condition)).
- This condition increases a creature's size by one category and removes any other conditions with the same stack ID, such as [Enlarged](https://bg3.wiki/wiki/Enlarged). However, it can stack with an [Elixir of The Colossus](https://bg3.wiki/wiki/Elixir_of_The_Colossus_(condition)) to increase a creature's size by two categories.
  - Notably, this is the only condition with stack ID `SIZE` that stacks with an Elixir of the Colossus in [Honour Mode](https://bg3.wiki/wiki/Honour_Mode).

## Sources of Giant's Rage

- [Giant's Rage](https://bg3.wiki/wiki/Giant%27s_Rage)

## Conditions with the same stack ID

Conditions with the

stack ID

SIZE

, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Enlarged](https://bg3.wiki/wiki/Enlarged_(duergar)) | • [Size](https://bg3.wiki/wiki/Creature_Size) is increased.<br>• Weapon attacks deal **1d4** more damage. Has [Advantage](https://bg3.wiki/wiki/Advantage) on [Strength](https://bg3.wiki/wiki/Strength) [Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw). |
| [Enlarged](https://bg3.wiki/wiki/Enlarged) | • [Size](https://bg3.wiki/wiki/Size) is increased.<br>• Weapon attacks deal **1d4** more damage. Has [Advantage](https://bg3.wiki/wiki/Advantage) on [Strength](https://bg3.wiki/wiki/Strength) [Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw). |
| [Enlarged](https://bg3.wiki/wiki/Enlarged_(Size_Instability)) | • [Size](https://bg3.wiki/wiki/Size) is increased.<br>• Weapon attacks deal **1d4** more damage. Has [Advantage](https://bg3.wiki/wiki/Advantage) on [Strength](https://bg3.wiki/wiki/Strength) [Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw). |
| [Frenzied Spores](https://bg3.wiki/wiki/Frenzied_Spores) | • Glut has increased hit points and [Strength](https://bg3.wiki/wiki/Strength).*[[See Notes](https://bg3.wiki/wiki/Frenzied_Spores#Notes)]* It has access to more spore spells. |
| [Giant Form](https://bg3.wiki/wiki/Giant_Form_(condition)) | • Affected entity's [size](https://bg3.wiki/wiki/Size) is increased. Its weapon attacks deal an additional 1d6 damage. It gains 27 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points), and has [Advantage](https://bg3.wiki/wiki/Advantage) on Strength [Checks](https://bg3.wiki/wiki/Ability_checks) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw). |
| Giant's Rage | • [Raging](https://bg3.wiki/wiki/Rage_(condition)) and increased in [size](https://bg3.wiki/wiki/Size). Deals an additional 2 damage (increased to 3 at barbarian level 9) with melee and improvised weapons,*[See Notes]* and 4 damage (increased to 6 at barbarian level 9) when throwing objects. • Also has [resistance](https://bg3.wiki/wiki/Resistance) to [Physical](https://bg3.wiki/wiki/Physical) damage and [Advantage](https://bg3.wiki/wiki/Advantage) on Strength [Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw). • Cannot cast or concentrate on [spells](https://bg3.wiki/wiki/Spells). |
| [Reduced](https://bg3.wiki/wiki/Reduced) | • [Size](https://bg3.wiki/wiki/Size) is reduced.<br>• Weapon attacks deal **1d4** less damage, and the affected entity has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) [Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).<br>• [Carrying capacity](https://bg3.wiki/wiki/Carrying_capacity) is also reduced by 25%. |
| [Reduced](https://bg3.wiki/wiki/Reduced_(Size_Instability)) | • [Size](https://bg3.wiki/wiki/Size) is reduced.<br>• Weapon attacks deal **1d4** less damage. Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) [Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).<br>• [Carrying Capacity](https://bg3.wiki/wiki/Carrying_Capacity) is reduced by 25% |
| [Reduced](https://bg3.wiki/wiki/Reduced_(duergar)) | • [Size](https://bg3.wiki/wiki/Size) is reduced.<br>• [Armour Class](https://bg3.wiki/wiki/Armour_Class) increased by 5<br>• Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) [Checks](https://bg3.wiki/wiki/Ability_Check) and Strength [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).<br>• Weapon attacks deal **1d4** less damage. |
