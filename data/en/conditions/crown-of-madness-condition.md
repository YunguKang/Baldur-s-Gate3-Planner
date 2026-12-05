---
id: crown-of-madness-condition
title_en: Crown of Madness (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Crown_of_Madness_(condition)
source_revision: 446418
source_lastmod: '2026-11-28T13:54:08Z'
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
- CROWN_OF_MADNESS
- CROWN_OF_MADNESS
---

# Crown of Madness (condition)

**Crown of Madness**

- Instilled with magical madness. Will attack the nearest creature, other than the spellcaster.

[Charmed](technical/charmed-status-group.md)

## Technical details

UID

`CROWN_OF_MADNESS`

[Stack ID](../core-rules/conditions.md): `CROWN_OF_MADNESS`

[Status groups](../core-rules/status-groups.md): [SG_Charmed](https://bg3.wiki/wiki/SG_Charmed), [SG_Condition](technical/sg-condition.md), [SG_Mad](technical/sg-mad.md)

[Loses duration](../core-rules/conditions.md): end of turn

[More properties](../core-rules/conditions.md): [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md), [LoseControl](technical/status-properties-losecontrol.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.

## Sources of Crown of Madness

- [Scroll of Crown of Madness](../items/consumables/scroll-of-crown-of-madness.md)
- [Crown of Madness](../spells/level-2/crown-of-madness.md)
- [Crowning Strike](../features/actions/crowning-strike.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `CROWN_OF_MADNESS`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Berserk](berserk-condition.md) | • A frenetic rage racks the affected entity's flesh. Its [Multiattacks](../features/actions/multiattack-flesh.md) each deal an additional 1d8 [Bludgeoning](../core-rules/damage-types/bludgeoning.md) damage and knocks targets [Prone](prone.md)<br>• It also gains [Resistance](../core-rules/resistances.md) to Slashing, Piercing, and Bludgeoning damage, and has [Advantage](../core-rules/advantage.md) on Strength [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md).<br>• This frenzy ends if the affected entity regains all its hit points. |
| Crown of Madness | • Instilled with magical madness. Will attack the nearest creature, other than the spellcaster. |
| [Shadow Possession](shadow-possession.md) | • Affected entity is possessed by frenzied shadows and will attack the nearest creature. Its weapon attacks deal an additional 1d4 [Necrotic](../core-rules/damage-types/necrotic.md) damage. |
