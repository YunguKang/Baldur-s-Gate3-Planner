---
id: shadow-possession
title_en: Shadow Possession
section: conditions
source_url: https://bg3.wiki/wiki/Shadow_Possession
source_revision: 445303
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- MAG_DEATH_DO_SHADOW_POSSESION
- CROWN_OF_MADNESS
---

# Shadow Possession

**Shadow Possession**

- Affected entity is possessed by frenzied shadows and will attack the nearest creature. Its weapon attacks deal an additional 1d4 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage.

[Cursed](https://bg3.wiki/wiki/Cursed_(status_group))

## Technical details

UID

`MAG_DEATH_DO_SHADOW_POSSESION`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `CROWN_OF_MADNESS`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Condition](https://bg3.wiki/wiki/SG_Condition), [SG_Mad](https://bg3.wiki/wiki/SG_Mad), [SG_Cursed](https://bg3.wiki/wiki/SG_Cursed), [SG_Possessed](https://bg3.wiki/wiki/SG_Possessed)

[More properties](https://bg3.wiki/wiki/Status_properties): [ApplyToDead](https://bg3.wiki/wiki/Status_properties/ApplyToDead), [InitiateCombat](https://bg3.wiki/wiki/Status_properties/InitiateCombat), [LoseControl](https://bg3.wiki/wiki/Status_properties/LoseControl), [OverheadOnTurn](https://bg3.wiki/wiki/Status_properties/OverheadOnTurn)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.

## Bugs

- When revived, this condition *should* force the affected character to spend each turn attacking the nearest creature (friend or foe). However, it is instantly removed from the wearer upon leaving the [Downed](https://bg3.wiki/wiki/Downed) state.

## Sources of Shadow Possession

- [After Death Do Us Part](https://bg3.wiki/wiki/After_Death_Do_Us_Part_(passive_feature))

## Conditions with the same stack ID

Conditions with the

stack ID

CROWN_OF_MADNESS

, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Berserk](https://bg3.wiki/wiki/Berserk_(condition)) | • A frenetic rage racks the affected entity's flesh. Its [Multiattacks](https://bg3.wiki/wiki/Multiattack_(Flesh)) each deal an additional 1d8 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) damage and knocks targets [Prone](https://bg3.wiki/wiki/Prone)<br>• It also gains [Resistance](https://bg3.wiki/wiki/Resistance) to Slashing, Piercing, and Bludgeoning damage, and has [Advantage](https://bg3.wiki/wiki/Advantage) on Strength [Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).<br>• This frenzy ends if the affected entity regains all its hit points. |
| [Crown of Madness](https://bg3.wiki/wiki/Crown_of_Madness_(condition)) | • Instilled with magical madness. Will attack the nearest creature, other than the spellcaster. |
| Shadow Possession | • Affected entity is possessed by frenzied shadows and will attack the nearest creature. Its weapon attacks deal an additional 1d4 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage. |
