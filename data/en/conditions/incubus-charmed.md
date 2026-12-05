---
id: incubus-charmed
title_en: Incubus Charmed
section: conditions
source_url: https://bg3.wiki/wiki/Incubus_Charmed
source_revision: 446899
source_lastmod: '2026-11-28T13:56:32Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- INCUBUS_CHARM
- DOMINATED
---

# Incubus Charmed

**Incubus Charmed**

- You are charmed by a devil and must support it in battle. You can make another [Saving Throw](../core-rules/saving-throws.md) against this effect after taking damage.

[Charmed](technical/charmed-status-group.md)

## Technical details

UID

`INCUBUS_CHARM`

[Stack ID](../core-rules/conditions.md): `DOMINATED`

[Status groups](../core-rules/status-groups.md): [SG_Charmed](https://bg3.wiki/wiki/SG_Charmed), [SG_Dominated](technical/sg-dominated.md), [SG_Possessed](https://bg3.wiki/wiki/SG_Possessed)

[More properties](../core-rules/conditions.md): [LoseControl](technical/status-properties-losecontrol.md)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.

## Sources of Incubus Charmed

- [Incubus Charm](../features/actions/incubus-charm.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `DOMINATED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Dominated](dominated-dominate-beast.md) | • Affected entity will follow and fight alongside the caster of this spell.<br>• Every time it takes damage, it may break the caster's control over it with a successful Wisdom [Saving Throw](../core-rules/saving-throws.md). |
| [Dominated](dominated.md) | • Affected entity will follow and fight alongside the caster of this spell.<br>• Every time it takes damage, it may break the caster's control over it with a successful Wisdom [Saving Throw](../core-rules/saving-throws.md). |
| Incubus Charmed | • You are charmed by a devil and must support it in battle. You can make another [Saving Throw](../core-rules/saving-throws.md) against this effect after taking damage. |
| [Seized By Planar Binding](seized-by-planar-binding.md) | • Affected entity follows and fights for the one who has bound it.<br>• Every time it takes damage, it may break the caster's control over it with a successful [Wisdom](../core-rules/abilities/wisdom.md) [Saving Throw](../core-rules/saving-throws.md). |
