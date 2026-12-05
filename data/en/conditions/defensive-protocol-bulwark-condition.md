---
id: defensive-protocol-bulwark-condition
title_en: 'Defensive Protocol: Bulwark (condition)'
section: conditions
source_url: https://bg3.wiki/wiki/Defensive_Protocol:_Bulwark_(condition)
source_revision: 435059
source_lastmod: '2026-11-28T13:55:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No status groups (temp)
- No stack type (temp)
- Condition pages with honour properties
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- BULWARK_MODE
---

# Defensive Protocol: Bulwark (condition)

**Defensive Protocol: Bulwark**

- While in this defensive state, the Steel Watcher becomes [Unyielding](unyielding-construct.md) and can use its [Repair Matrix](repair-matrix.md), [Hellfire Missiles](../features/actions/hellfire-missiles.md) and [Repelling Protocol](../features/actions/repelling-protocol.md).
- Also grants 75 [temporary hit points](../core-rules/hit-points.md).
- If the Steel Watcher loses these temporary hit points, he automatically uses [Terminate Bulwark Protocol](../features/actions/terminate-bulwark-protocol.md) and loses this condition.
- If hit by a [Flashblinder](../items/consumables/flashblinder.md), the Steel Watcher loses this condition.

### Honour mode

- Grants 200 [temporary hit points](../core-rules/hit-points.md) instead of 75.
- [Unyielding Construct](unyielding-construct.md) damage threshold increased from 15 to 40.

## Technical details

[Stack ID](../core-rules/conditions.md): `BULWARK_MODE`

[Loses duration](../core-rules/conditions.md): start of turn

[Stack priority](../core-rules/conditions.md): 0

[More properties](../core-rules/conditions.md): [UnavailableInActiveRoll](technical/status-properties-unavailableinactiveroll.md)

## Grants:

- **[Repelling Protocol](../features/actions/repelling-protocol.md) (Bonus Action)**: Expel a wave of force to push assailants back 8 m (27 ft) and knock them [Prone](prone.md).

- **[Targeting Protocol: Hellfire Missiles](../features/actions/targeting-protocol-hellfire-missiles.md) (Action)**: Prime and aim your [Hellfire Missiles](../features/actions/hellfire-missiles.md) at a target to fire on your next turn. (Recharge: Per turn.)

## Condition: Unyielding Construct

**[Unyielding Construct](unyielding-construct.md)**

- Only an attack dealing at least 15 damage can harm this Steel Watcher.

## Condition: Repair Matrix

**[Repair Matrix](repair-matrix.md)**

- At the start of its turn, restorative servos heal this Steel Watcher for 3d8 [Hit Points](../core-rules/hit-points.md).

## Notes

- While active, this condition blocks [Movement Speed](../core-rules/resources.md) and [Reactions](../core-rules/resources.md).

## Sources of Defensive Protocol: Bulwark

- [Defensive Protocol: Bulwark](../features/actions/defensive-protocol-bulwark.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `BULWARK_MODE`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Defensive Protocol: Bulwark | • While in this defensive state, the Steel Watcher becomes [Unyielding](unyielding-construct.md) and can use its [Repair Matrix](repair-matrix.md), [Hellfire Missiles](../features/actions/hellfire-missiles.md) and [Repelling Protocol](../features/actions/repelling-protocol.md).<br>• Also grants 75 [temporary hit points](../core-rules/hit-points.md).<br>• If the Steel Watcher loses these temporary hit points, he automatically uses [Terminate Bulwark Protocol](../features/actions/terminate-bulwark-protocol.md) and loses this condition.<br>• If hit by a [Flashblinder](../items/consumables/flashblinder.md), the Steel Watcher loses this condition. |
| [Detonation Impending!](detonation-impending.md) | • This Steel Watcher is preparing to [Self-Detonate](../features/actions/self-detonate.md). |
