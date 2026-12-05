---
id: coerced
title_en: Coerced
section: conditions
source_url: https://bg3.wiki/wiki/Coerced
source_revision: 446386
source_lastmod: '2026-11-28T13:55:55Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- Has status groups
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- UND_NERE_COERCION
- DOWNED
---

# Coerced

**Coerced**

- Forced to fight for Nere and takes 1d6 [Psychic](../core-rules/damage-types/psychic.md) each turn.
- Ends upon taking any non-Psychic damage.

[Charmed](technical/charmed-status-group.md)

## Technical details

UID

`UND_NERE_COERCION`

[Stack ID](../core-rules/conditions.md): `DOWNED`

[Status groups](../core-rules/status-groups.md): [SG_Charmed](https://bg3.wiki/wiki/SG_Charmed)

[Loses duration](../core-rules/conditions.md): start of turn

[Stack priority](../core-rules/conditions.md): 0

[More properties](../core-rules/conditions.md): [ForceOverhead](technical/status-properties-forceoverhead.md), [LoseControl](technical/status-properties-losecontrol.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.

## Sources of Coerced

- [Wicked Coercion](../spells/level-2/wicked-coercion.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `DOWNED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Coerced | • Forced to fight for Nere and takes 1d6 [Psychic](../core-rules/damage-types/psychic.md) each turn.<br>• Ends upon taking any non-Psychic damage. |
| [Downed](downed.md) | • If you reach 0 hit points, you fall Unconscious and must make [Death Saving Throws](../core-rules/death-saving-throw.md). On 3 successes, you stop bleeding out and become Stable. On 3 failures, you [Die](dead.md).<br>• Any damage you receive while unconscious counts as one failure.<br>• If you regain any [Hit Points](../core-rules/hit-points.md), the condition is removed. If an ally [helps](../features/actions/help.md) you, you regain 1 hit point. |
