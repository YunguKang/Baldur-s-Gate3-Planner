---
id: stricken-with-slimy-doom
title_en: Stricken With Slimy Doom
section: conditions
source_url: https://bg3.wiki/wiki/Stricken_With_Slimy_Doom
source_revision: 447947
source_lastmod: '2026-11-28T13:54:32Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Has tick type
- Bugs
- Conditions
uids:
- CONTAGION_SLIMY_DOOM
- CONTAGION_SLIMY_DOOM
---

# Stricken With Slimy Doom

**Stricken With Slimy Doom**

- Affected entity oozes waxy, globulous blood. It has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Constitution](https://bg3.wiki/wiki/Constitution) [Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- In addition, whenever it takes damage, it is [Stunned](https://bg3.wiki/wiki/Stunned_(condition)) until the end of its next turn.

[Diseased](https://bg3.wiki/wiki/Diseased_(status_group))

## Technical details

UID

`CONTAGION_SLIMY_DOOM`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `CONTAGION_SLIMY_DOOM`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Disease](https://bg3.wiki/wiki/SG_Disease)

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): start of turn

## Passive: Slimy Doom: Stunned

[Slimy Doom: Stunned](https://bg3.wiki/wiki/Slimy_Doom:_Stunned)

When the affected entity is hit with an attack, it becomes [Stunned](https://bg3.wiki/wiki/Stunned_(condition)) for 1 turn.

## Bugs

- A creature will not be stunned if it has another passive feature which also triggers on taking damage (more precisely, any passive with an `OnDamaged` `StatsFunctorContext`). An example is [Gortash](https://bg3.wiki/wiki/Enver_Gortash) with [Invoke the Black Hand](https://bg3.wiki/wiki/Invoke_the_Black_Hand).

## Sources of Stricken With Slimy Doom

- [Contagion Poisoned: Stage 3](https://bg3.wiki/wiki/Contagion_Poisoned:_Stage_3_(Slimy_Doom))
