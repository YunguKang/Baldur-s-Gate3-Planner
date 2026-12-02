---
id: hexblades-curse-condition
title_en: Hexblade's Curse (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Hexblade's_Curse_(condition)
source_revision: 446848
source_lastmod: '2026-11-28T13:57:05Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Bugs
- Conditions
uids:
- HEXBLADES_CURSE
---

# Hexblade's Curse (condition)

**Hexblade's Curse**

- Cursed by a Hexblade warlock. The warlock who cursed this entity adds their [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) to damage rolls against them. The number they need to [roll](https://bg3.wiki/wiki/Attack_roll) a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit) while attacking this entity is also reduced by 1.

## Technical details

UID

`HEXBLADES_CURSE`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_RemoveOnRespec](https://bg3.wiki/wiki/SG_RemoveOnRespec)

[More properties](https://bg3.wiki/wiki/Status_properties): [ApplyToDead](https://bg3.wiki/wiki/Status_properties/ApplyToDead), [BringIntoCombat](https://bg3.wiki/wiki/Status_properties/BringIntoCombat), [InitiateCombat](https://bg3.wiki/wiki/Status_properties/InitiateCombat)

## Bugs

- Hexblade's Curse includes a `BoostContext` check of `OnAttack`. Though this lacks an associated `BoostConditions` check, it causes a situation where the effect of this condition is inactive until the Warlock makes an initial attack. This is most noticeable after reloading a save file in which the Warlock already has Hexblade's Curse applied to an enemy.

## Sources of Hexblade's Curse

- [Hexed Weapon](https://bg3.wiki/wiki/Hexed_Weapon)
- [Hexblade's Curse](https://bg3.wiki/wiki/Hexblade%27s_Curse)
