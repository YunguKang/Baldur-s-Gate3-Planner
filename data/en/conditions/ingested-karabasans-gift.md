---
id: ingested-karabasans-gift
title_en: Ingested Karabasan's Gift
section: conditions
source_url: https://bg3.wiki/wiki/Ingested_Karabasan's_Gift
source_revision: 443814
source_lastmod: '2026-11-28T13:57:12Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- LOW_SERIALKILLER_POISONEDWINE
- DRUNK
---

# Ingested Karabasan's Gift

**Ingested Karabasan's Gift**

- After 1 turn the affected entity will become [Paralysed](paralysed.md)

## Technical details

UID

`LOW_SERIALKILLER_POISONEDWINE`

[Stack ID](../core-rules/conditions.md): `DRUNK`

[More properties](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md)

## Condition: Paralysed

**[Paralysed](paralysed.md)**

Duration: 2 turns

- Affected entity can't move or take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md).
- Attacks against the entity are always [critical hits](../core-rules/critical-hit.md) if the attacker is within 3 m (10 ft).
- Attack rolls against the entity have [Advantage](../core-rules/advantage.md).
- Affected entity automatically fails all [Strength](../core-rules/abilities/strength.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md).

## Notes

- Counterintuitively this condition does not inflict [Paralysed (Karabasan's Gift)](paralysed-karabasans-gift.md). It inflicts `LOW_SERIALKILLER_PARALYZED` which is mechanically identical to [Paralysed](paralysed.md)

## Sources of Ingested Karabasan's Gift

- [Karabasan's Gift](../items/consumables/karabasans-gift.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `DRUNK`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Drunk](drunk.md) | • Has [Disadvantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) and [Charisma](../core-rules/abilities/charisma.md) [Checks](../core-rules/abilities.md). |
| [Firewine Belly](firewine-belly.md) | • Drunk on Firewine. Has [Disadvantage](../core-rules/advantage.md) on [Charisma](../core-rules/abilities/charisma.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Checks](../core-rules/abilities.md)<br>• If the drunk entity is killed with [Fire](../core-rules/damage-types/fire.md), a [Firewine Explosion](../features/actions/firewine-explosion.md) occurs. |
| [Hungover](hungover.md) | • You have [Disadvantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) and [Charisma](../core-rules/abilities/charisma.md) [Checks](../core-rules/abilities.md).<br>• You tell yourself 'I'm never drinking again'. You're a liar. |
| Ingested Karabasan's Gift | • After 1 turn the affected entity will become [Paralysed](paralysed.md) |
