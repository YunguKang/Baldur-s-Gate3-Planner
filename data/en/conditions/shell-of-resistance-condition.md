---
id: shell-of-resistance-condition
title_en: Shell of Resistance (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Shell_of_Resistance_(condition)
source_revision: 436908
source_lastmod: '2026-11-28T13:56:25Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups
- No tick type
- Has stack type
- Has stack priority
- No status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- WYR_GORTASH_SHIELD_BUFF
- WYR_GORTASH_SHIELD
---

# Shell of Resistance (condition)

**Shell of Resistance**

- Gortash has [Immunity](https://bg3.wiki/wiki/Immunity) to [Thunder](https://bg3.wiki/wiki/Thunder) damage, [Resistance](https://bg3.wiki/wiki/Resistance) to physical and elemental damage for one turn,*[See: Bugs]* an extra [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) and 3 m (10 ft) extra [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed).

## Technical details

UID

`WYR_GORTASH_SHIELD_BUFF`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `WYR_GORTASH_SHIELD`

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): start of turn

[If already applied](https://bg3.wiki/wiki/Conditions#Stack_type): replace current

[Stack priority](https://bg3.wiki/wiki/Stack_priority): 2

## Notes

- Gortash receives:
  - Immunity to [Fire](https://bg3.wiki/wiki/Fire) and [Thunder](https://bg3.wiki/wiki/Thunder) damage.
  - Resistance to [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning), [Piercing](https://bg3.wiki/wiki/Piercing), [Slashing](https://bg3.wiki/wiki/Slashing), [Cold](https://bg3.wiki/wiki/Cold), [Lightning](https://bg3.wiki/wiki/Lightning), [Poison](https://bg3.wiki/wiki/Poison), [Necrotic](https://bg3.wiki/wiki/Necrotic), and [Radiant](https://bg3.wiki/wiki/Radiant) damage.
- Although it's often referred to as "elemental damage," Gortash does not receive resistance to [Acid](https://bg3.wiki/wiki/Acid) damage.

## Bugs

- Gortash becomes immune to [Fire](https://bg3.wiki/wiki/Fire) damage as well, despite not being mentioned in the tooltip. This may be related to `WYR_GORTASH_SHIELD_BUFF_TACTICIAN` which is a condition that exists in the game files but is never applied and seems to have an incomplete definition. It was presumably meant to grant Gortash immunity to Thunder and Fire on Tactician and Honour [difficulties](https://bg3.wiki/wiki/Difficulty) only; instead, both immunities are granted by the regular version, which is applied across all difficulty modes.

## Sources of Shell of Resistance

- [Shell of Resistance](https://bg3.wiki/wiki/Shell_of_Resistance)

## Conditions with the same stack ID

Conditions with the

stack ID

WYR_GORTASH_SHIELD

, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Malfunctioning Shell of Resistance](https://bg3.wiki/wiki/Malfunctioning_Shell_of_Resistance_(condition)) | • The [Micromodron Force Curtain](https://bg3.wiki/wiki/Micromodron_Force_Curtain) malfunctioned, making this character [vulnerable](https://bg3.wiki/wiki/Vulnerable) to elemental damage for one turn. |
| Shell of Resistance | • Gortash has [Immunity](https://bg3.wiki/wiki/Immunity) to [Thunder](https://bg3.wiki/wiki/Thunder) damage, [Resistance](https://bg3.wiki/wiki/Resistance) to physical and elemental damage for one turn,*[See: Bugs]* an extra [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) and 3 m (10 ft) extra [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed). |
