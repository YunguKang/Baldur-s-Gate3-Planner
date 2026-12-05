---
id: berserk-condition
title_en: Berserk (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Berserk_(condition)
source_revision: 446253
source_lastmod: '2026-11-28T13:54:59Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- SHA_NECROMANCER_FLESH_BERSERK
- CROWN_OF_MADNESS
---

# Berserk (condition)

**Berserk**

- A frenetic rage racks the affected entity's flesh. Its [Multiattacks](../features/actions/multiattack-flesh.md) each deal an additional 1d8 [Bludgeoning](../core-rules/damage-types/bludgeoning.md) damage and knocks targets [Prone](prone.md)
- It also gains [Resistance](../core-rules/resistances.md) to Slashing, Piercing, and Bludgeoning damage, and has [Advantage](../core-rules/advantage.md) on Strength [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md).
- This frenzy ends if the affected entity regains all its hit points.

## Technical details

UID

`SHA_NECROMANCER_FLESH_BERSERK`

[Stack ID](../core-rules/conditions.md): `CROWN_OF_MADNESS`

[Status groups](../core-rules/status-groups.md): [SG_Mad](technical/sg-mad.md), [SG_Rage](technical/sg-rage.md)

[Loses duration](../core-rules/conditions.md): start of turn

[More properties](../core-rules/conditions.md): [LoseControl](technical/status-properties-losecontrol.md)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.

## Sources of Berserk

- [Corpulent Rage](../features/actions/corpulent-rage.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `CROWN_OF_MADNESS`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Berserk | • A frenetic rage racks the affected entity's flesh. Its [Multiattacks](../features/actions/multiattack-flesh.md) each deal an additional 1d8 [Bludgeoning](../core-rules/damage-types/bludgeoning.md) damage and knocks targets [Prone](prone.md)<br>• It also gains [Resistance](../core-rules/resistances.md) to Slashing, Piercing, and Bludgeoning damage, and has [Advantage](../core-rules/advantage.md) on Strength [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md).<br>• This frenzy ends if the affected entity regains all its hit points. |
| [Crown of Madness](crown-of-madness-condition.md) | • Instilled with magical madness. Will attack the nearest creature, other than the spellcaster. |
| [Shadow Possession](shadow-possession.md) | • Affected entity is possessed by frenzied shadows and will attack the nearest creature. Its weapon attacks deal an additional 1d4 [Necrotic](../core-rules/damage-types/necrotic.md) damage. |
