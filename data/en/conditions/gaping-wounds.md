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

- Successful attacks against the creature deal an additional 2 [Piercing](../core-rules/damage-types/piercing.md) damage.
- Removed by healing.

### Honour mode

- The +2 bonus damage is instead added to the original attack's damage roll, adopting its damage type.

## Technical details

UID

`GAPING_WOUND`

[Stack ID](../core-rules/conditions.md): `GAPING_WOUND`

[Status groups](../core-rules/status-groups.md): [SG_Condition](technical/sg-condition.md)

[Loses duration](../core-rules/conditions.md): start of turn

[More properties](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## Bugs

- The 2 [Piercing](../core-rules/damage-types/piercing.md) damage does not trigger effects requiring piercing damage, such as [Prophecy: A Little Prick](prophecy-a-little-prick.md), because the piercing damage dealt to the enemy is from a passive effect placed *on* the enemy, rather than originating from the attacker which is necessary to trigger such effects.
- Honour Mode changes the effect of this condition to a simple +2 to damage rolls, to ensure that it doesn't trigger [damage riders](https://bg3.wiki/wiki/Damage_rider). This causes it to adopt the original damage type of the attack, instead of always inflicting +2 piercing damage.
  - This additional damage also lacks a check for attack rolls, and thus adds damage to *any* source of damage.

## Sources of Gaping Wounds

- [Bite (Alioramus)](../features/actions/bite-alioramus.md)
- [Bite (Cloaker)](../features/actions/bite-cloaker.md)
- [Multiattack (Cloaker)](../features/actions/multiattack-cloaker.md)
- [Spiritual Weapon: Spear](../spells/level-2/spiritual-weapon-spear.md)
- [Spiritual Weapon: Trident](../spells/level-2/spiritual-weapon-trident.md)
- [Piercing Shot](../features/actions/piercing-shot.md)
- [Piercing Strike](../features/actions/piercing-strike.md)
- [Piercing Strike (Spiritual Weapon)](../features/actions/piercing-strike-spiritual-weapon.md)
