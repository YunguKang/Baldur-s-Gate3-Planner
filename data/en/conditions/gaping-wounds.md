---
id: gaping-wounds
title_en: Gaping Wounds
section: conditions
source_url: https://bg3.wiki/wiki/Gaping_Wounds
source_revision: 443536
source_lastmod: '2026-11-28T13:54:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Condition pages with honour properties
- Has status groups
- No tick type
- Has status properties
- Bugs
- Conditions
uids:
- GAPING_WOUND
- GAPING_WOUND
---

# Gaping Wounds

**Gaping Wounds**

- Successful attacks against the creature deal an additional 2 [Piercing](https://bg3.wiki/wiki/Piercing) damage.
- Removed by healing.

### Honour mode

- The +2 bonus damage is instead added to the original attack's damage roll, adopting its damage type.

## Technical details

UID

`GAPING_WOUND`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `GAPING_WOUND`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Condition](https://bg3.wiki/wiki/SG_Condition)

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): start of turn

[More properties](https://bg3.wiki/wiki/Status_properties): [InitiateCombat](https://bg3.wiki/wiki/Status_properties/InitiateCombat)

## Bugs

- The 2 [Piercing](https://bg3.wiki/wiki/Piercing) damage does not trigger effects requiring piercing damage, such as [Prophecy: A Little Prick](https://bg3.wiki/wiki/Prophecy:_A_Little_Prick), because the piercing damage dealt to the enemy is from a passive effect placed *on* the enemy, rather than originating from the attacker which is necessary to trigger such effects.
- Honour Mode changes the effect of this condition to a simple +2 to damage rolls, to ensure that it doesn't trigger [damage riders](https://bg3.wiki/wiki/Damage_rider). This causes it to adopt the original damage type of the attack, instead of always inflicting +2 piercing damage.
  - This additional damage also lacks a check for attack rolls, and thus adds damage to *any* source of damage.

## Sources of Gaping Wounds

- [Bite (Alioramus)](https://bg3.wiki/wiki/Bite_(Alioramus))
- [Bite (Cloaker)](https://bg3.wiki/wiki/Bite_(Cloaker))
- [Multiattack (Cloaker)](https://bg3.wiki/wiki/Multiattack_(Cloaker))
- [Spiritual Weapon: Spear](https://bg3.wiki/wiki/Spiritual_Weapon:_Spear)
- [Spiritual Weapon: Trident](https://bg3.wiki/wiki/Spiritual_Weapon:_Trident)
- [Piercing Shot](https://bg3.wiki/wiki/Piercing_Shot)
- [Piercing Strike](https://bg3.wiki/wiki/Piercing_Strike)
- [Piercing Strike (Spiritual Weapon)](https://bg3.wiki/wiki/Piercing_Strike_(Spiritual_Weapon))
