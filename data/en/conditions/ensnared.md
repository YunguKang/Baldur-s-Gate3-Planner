---
id: ensnared
title_en: Ensnared
section: conditions
source_url: https://bg3.wiki/wiki/Ensnared
source_revision: 442977
source_lastmod: '2026-11-28T13:54:15Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions with shared stack IDs
- Damage Rider As Source
- Conditions
uids:
- ENSNARED
- ENSNARED
---

# Ensnared

> This article is about the Ensnared condition applied by [Dryads](../creatures/dryad-conjure-woodland-being.md). For the condition applied by [Ensnaring Strike](../spells/level-1/ensnaring-strike.md), see [Ensnared (Ensnaring Strike)](ensnared-ensnaring-strike.md). For the condition applied by the class action [Net](../features/actions/net.md), see [Ensnared (Net)](ensnared-net.md).

**Ensnared**

- Affected entity can't move.
- [Attack Rolls](../core-rules/attacks.md) against it have [Advantage](../core-rules/advantage.md), while its Attack Rolls and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) have [Disadvantage](../core-rules/advantage.md).

## Technical details

UID

`ENSNARED`

[Stack ID](../core-rules/conditions.md): `ENSNARED`

[Status groups](../core-rules/status-groups.md): [SG_Restrained](technical/restrained-status-group.md), [SG_Condition](technical/sg-condition.md)

[Loses duration](../core-rules/conditions.md): end of turn

[More properties](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## Notes

- Ensnared creatures cannot make an attack of opportunity despite the game warning of it with the red arrow.

## Sources of Ensnared

- [Twisted Oak Crook](../equipment/weapons/twisted-oak-crook.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `ENSNARED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Constricted](constricted.md) | • Affected entity can't move. [Attack Rolls](../core-rules/attacks.md) against it have [Advantage](../core-rules/advantage.md), while its attack rolls and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) have [Disadvantage](../core-rules/advantage.md).<br>• The entity takes 2d6+2 [Piercing](../core-rules/damage-types/piercing.md) and 1d4 [Necrotic](../core-rules/damage-types/necrotic.md) per turn.<br>• Can be removed by [Help](../features/actions/help.md). |
| Ensnared | • Affected entity can't move.<br>• [Attack Rolls](../core-rules/attacks.md) against it have [Advantage](../core-rules/advantage.md), while its Attack Rolls and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) have [Disadvantage](../core-rules/advantage.md). |
| [Entangled](entangled.md) | • Cannot move.<br>• [Attack Rolls](../core-rules/attacks.md) against the creature have [Advantage](../core-rules/advantage.md), while the creature's Attack Rolls and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) have [Disadvantage](../core-rules/advantage.md). |
| [Necromantic Restraints](necromantic-restraints.md) | • Affected entity can't move. |
| [Shadow-Cursed Vines](shadow-cursed-vines-condition.md) | • Affected entity can't move and takes 1d4 [Necrotic](../core-rules/damage-types/necrotic.md)[DRS](../core-rules/damage-mechanics.md) damage per turn. [Attack Rolls](../core-rules/attacks.md) against it have [Advantage](../core-rules/advantage.md), while its Attack Rolls and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) have [Disadvantage](../core-rules/advantage.md). |
| [Weavebound Vines](weavebound-vines.md) | • Vines crafted from the very Weave itself - a most unorthodox enchantment.<br>• Incapacitates the affected entity. Dispelled when the entity is attacked. |
