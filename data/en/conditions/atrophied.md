---
id: atrophied
title_en: Atrophied
section: conditions
source_url: https://bg3.wiki/wiki/Atrophied
source_revision: 442100
source_lastmod: '2026-11-28T13:55:59Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Conditions without sources
- Has status properties
- Bugs
- Conditions
uids:
- ABILITYSCORE_DEATH
- ABILITYSCORE_DEATH
---

# Atrophied

**Atrophied**

- One of the affected entity's [Abilities](../core-rules/abilities.md) has been reduced to 0, causing it to die instantly.*[See: Bugs]*

## Technical details

UID

`ABILITYSCORE_DEATH`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `ABILITYSCORE_DEATH`

[More properties](https://bg3.wiki/wiki/Status_properties): [ApplyToDead](https://bg3.wiki/wiki/Status_properties/ApplyToDead)

## Notes

- Some characters are immune from this effect including:
  - [Ketheric Thorm](https://bg3.wiki/wiki/Ketheric_Thorm) during the fight on the [Moonrise Towers Rooftop](https://bg3.wiki/wiki/Moonrise_Towers_Rooftop)
  - [Raphael](https://bg3.wiki/wiki/Raphael)
  - [Ansur](https://bg3.wiki/wiki/Ansur)

## Bugs

- Not every condition that reduces an ability score to 0 triggers death via Atrophied. The conditions capable of doing so are:
  - [Absolute Consumption](https://bg3.wiki/wiki/Absolute_Consumption_(stage_1))
  - [Absorbed Intellect](https://bg3.wiki/wiki/Absorbed_Intellect_(stage_1))
  - [Devoured Intellect](https://bg3.wiki/wiki/Devoured_Intellect)
  - [Her Voice: the End of All](https://bg3.wiki/wiki/Her_Voice:_the_End_of_All)
  - [Infected](https://bg3.wiki/wiki/Infected)
  - [Septic](https://bg3.wiki/wiki/Septic)
  - [Strength Drain](https://bg3.wiki/wiki/Strength_Drain_(condition))
  - [Tharchiate Withering](https://bg3.wiki/wiki/Tharchiate_Withering)
  - [Trembling Legs](https://bg3.wiki/wiki/Trembling_Legs)
- This means a character is not killed by Atrophied if the condition that reduces the ability score to 0 is not on the list above. Other conditions, such as [Ability Drain](https://bg3.wiki/wiki/Ability_Drain), are still useful, as they can lower the ability score enough for one of the listed conditions to trigger Atrophied when applied last.
