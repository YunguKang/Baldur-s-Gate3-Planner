---
id: heat
title_en: Heat
section: conditions
source_url: https://bg3.wiki/wiki/Heat
source_revision: 443664
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack priority (temp)
- Has tick type
- Has stack type
- Has status properties
- Bugs
- Conditions
uids:
- MAG_FIRE_HEAT
- MAG_FIRE_HEAT
---

# Heat

> This article is about the condition. For items that grant or interact with it, see [Heat set](https://bg3.wiki/wiki/Heat_set).

**Heat**

- Engulfed by a vengeful fire. Takes 1d4 [Fire](../core-rules/damage-types/fire.md) damage each turn, but can use [Heat Convergence](https://bg3.wiki/wiki/Heat_Convergence).
- **Heat Convergence** consumes all remaining turns of **Heat** to deal extra [Fire](../core-rules/damage-types/fire.md) damage on their next fire spell or attack.
- **Heat** has a maximum Duration: 7 turns.

## Technical details

UID

`MAG_FIRE_HEAT`

[Stack ID](../core-rules/conditions.md): `MAG_FIRE_HEAT`

[Loses duration](../core-rules/conditions.md): start of turn

[If already applied](../core-rules/conditions.md): add to duration

[More properties](../core-rules/conditions.md): [Burning](technical/status-properties-burning.md), [DisableOverhead](technical/status-properties-disableoverhead.md)

## Passive: Heat Convergence

[Heat Convergence](https://bg3.wiki/wiki/Heat_Convergence)

Consume your [Heat](heat.md) to fuel a powerful attack.

The next time you deal Fire damage, you deal an additional 1 [Fire](../core-rules/damage-types/fire.md) damage for every turn of [Heat](heat.md) remaining.

- Toggleable

## Bugs

- Depending on the source of the Heat status, some damage riders increase the damage a character receives each turn, including:
  - [Lightning Charges](lightning-charges.md)
  - [Radiant](../core-rules/damage-types/radiant.md) damage from the [Callous Glow Ring](../equipment/rings/callous-glow-ring.md)
  - [Psionic Overload](../features/illithid-powers/psionic-overload.md)

## Sources of Heat

- [Gripped by Kereska's Flame](https://bg3.wiki/wiki/Gripped_by_Kereska's_Flame)
- [Thermodynamo Axe](../equipment/weapons/thermodynamo-axe.md)
- [Arcane Ashes](https://bg3.wiki/wiki/Arcane_Ashes)
- [Cinders](../features/passive/cinders.md)
- [Fervent Flames](../features/passive/fervent-flames.md)
- [Thermodynamo](../features/passive/thermodynamo.md)
- [Self Immolation](../features/actions/self-immolation.md)
