---
id: arcane-charge
title_en: Arcane Charge
section: conditions
source_url: https://bg3.wiki/wiki/Arcane_Charge
source_revision: 445768
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Bugs
- Conditions
uids:
- MAG_GISH_ARCANE_CHARGE
- MAG_GISH_ARCANE_CHARGE
---

# Arcane Charge

**Arcane Charge**

- While damaging [Threatened](threatened.md) entities, deal +2 bonus damage with spells.*[See: Bugs]*

## Technical details

UID

`MAG_GISH_ARCANE_CHARGE`

[Stack ID](../core-rules/conditions.md): `MAG_GISH_ARCANE_CHARGE`

## Notes

- If a single attack does multiple independent instances of damage, Arcane Charge boosts each one, so spells like [Magic Missile](../spells/level-1/magic-missile.md) benefit the most.
- Some [damage riders](https://bg3.wiki/wiki/Damage_rider) behave as independent sources of damage and get boosted by Arcane Charge. See [DRS effects](https://bg3.wiki/wiki/DRS_effects) for a comprehensive list of damage riders that work like this.

## Bugs

- The in-game tooltip is incorrect based on the way the effect is coded, and reads as follows: *"While Threatened, affected entity has a +2 bonus to damage with spells."* However, having the Arcane Charge condition causes a creature to deal bonus spell damage against *any* [Threatened](threatened.md) creature; the one with the condition does not necessarily need to be Threatened.

## Sources of Arcane Charge

- [Bided Time](../equipment/armour/bided-time.md)
- [Boots of Arcane Bolstering](../equipment/footwear/boots-of-arcane-bolstering.md)
- [Accretion](../features/passive/accretion.md)
- [Rapid Caster](../features/passive/rapid-caster.md)
- [Time Thoroughly Bided](../features/passive/time-thoroughly-bided.md)
