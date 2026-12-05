---
id: constricted
title_en: Constricted
section: conditions
source_url: https://bg3.wiki/wiki/Constricted
source_revision: 442455
source_lastmod: '2026-11-28T13:54:49Z'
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
- BLIGHT_ENTANGLE
- ENSNARED
---

# Constricted

**Constricted**

- Affected entity can't move. [Attack Rolls](../core-rules/attacks.md) against it have [Advantage](../core-rules/advantage.md), while its attack rolls and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) have [Disadvantage](../core-rules/advantage.md).
- The entity takes 2d6+2 [Piercing](../core-rules/damage-types/piercing.md) and 1d4 [Necrotic](../core-rules/damage-types/necrotic.md) per turn.
- Can be removed by [Help](../features/actions/help.md).

## Technical details

UID

`BLIGHT_ENTANGLE`

[Stack ID](../core-rules/conditions.md): `ENSNARED`

[Status groups](../core-rules/status-groups.md): [SG_Restrained](technical/restrained-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Surface](technical/sg-surface.md)

[Loses duration](../core-rules/conditions.md): start of turn

[More properties](../core-rules/conditions.md): [TickingWithSource](technical/status-properties-tickingwithsource.md)

## Sources of Constricted

- [Constrict](../features/actions/constrict.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `ENSNARED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Constricted | • Affected entity can't move. [Attack Rolls](../core-rules/attacks.md) against it have [Advantage](../core-rules/advantage.md), while its attack rolls and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) have [Disadvantage](../core-rules/advantage.md).<br>• The entity takes 2d6+2 [Piercing](../core-rules/damage-types/piercing.md) and 1d4 [Necrotic](../core-rules/damage-types/necrotic.md) per turn.<br>• Can be removed by [Help](../features/actions/help.md). |
| [Ensnared](ensnared.md) | • Affected entity can't move.<br>• [Attack Rolls](../core-rules/attacks.md) against it have [Advantage](../core-rules/advantage.md), while its Attack Rolls and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) have [Disadvantage](../core-rules/advantage.md). |
| [Entangled](entangled.md) | • Cannot move.<br>• [Attack Rolls](../core-rules/attacks.md) against the creature have [Advantage](../core-rules/advantage.md), while the creature's Attack Rolls and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) have [Disadvantage](../core-rules/advantage.md). |
| [Necromantic Restraints](necromantic-restraints.md) | • Affected entity can't move. |
| [Shadow-Cursed Vines](shadow-cursed-vines-condition.md) | • Affected entity can't move and takes 1d4 [Necrotic](../core-rules/damage-types/necrotic.md)[DRS](../core-rules/damage-mechanics.md) damage per turn. [Attack Rolls](../core-rules/attacks.md) against it have [Advantage](../core-rules/advantage.md), while its Attack Rolls and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) have [Disadvantage](../core-rules/advantage.md). |
| [Weavebound Vines](weavebound-vines.md) | • Vines crafted from the very Weave itself - a most unorthodox enchantment.<br>• Incapacitates the affected entity. Dispelled when the entity is attacked. |
