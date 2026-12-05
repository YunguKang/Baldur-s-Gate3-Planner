---
id: detonation-impending
title_en: Detonation Impending!
section: conditions
source_url: https://bg3.wiki/wiki/Detonation_Impending!
source_revision: 442617
source_lastmod: '2026-11-28T13:54:49Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No status groups (temp)
- No stack type (temp)
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- BULWARK_MODE
---

# Detonation Impending!

**Detonation Impending!**

- This Steel Watcher is preparing to [Self-Detonate](../features/actions/self-detonate.md).

## Technical details

[Stack ID](../core-rules/conditions.md): `BULWARK_MODE`

[Loses duration](../core-rules/conditions.md): start of turn

[Stack priority](../core-rules/conditions.md): 0

[More properties](../core-rules/conditions.md): [UnavailableInActiveRoll](technical/status-properties-unavailableinactiveroll.md)

## Notes

- For [Steel Watcher Titans](../creatures/steel-watcher-titan.md), [Self-Detonate (Steel Watcher Titan)](../features/actions/self-detonate-steel-watcher-titan.md) is similar to the [Steel Watcher's](../races/steel-watcher.md) free action [Self-Detonate](../features/actions/self-detonate.md).
- Multiple stacks of Detonation Impending! are possible under certain circumstances, notably:
  - By reducing a Steel Watcher to 0 HP while it is [Malfunctioning](malfunctioning.md) or [Stunned](stunned.md) if it does not have the **Detonation Impending!** condition - after which it regains 1 HP and gains two instances of **Detonation Impending!** immediately.
  - Casting [Hold Monster](../spells/level-5/hold-monster.md) on a Steel Watcher that has at least one stack of **Detonation Impending!** - which adds one additional stack each time the spell is successfully cast.
    - The second method seems to allow for unlimited stacks of the condition.
- If a Steel Watcher with multiple stacks of **Detonation Impending!** is allowed to [Self-Detonate](../features/actions/self-detonate.md) on its turn, it detonates once.
  - If killed before its turn, it detonates as often as it had **Detonation Impending!** stacks. (Verified only for normal Steel Watchers)
- Blocks usage of [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), [Movement Speed](../core-rules/resources.md), and [Reactions](../core-rules/resources.md).

## Sources of Detonation Impending!

- [Failsafe Protocol](../features/passive/failsafe-protocol.md)
- [Self-Detonation Protocol](../features/actions/self-detonation-protocol.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `BULWARK_MODE`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Defensive Protocol: Bulwark](defensive-protocol-bulwark-condition.md) | • While in this defensive state, the Steel Watcher becomes [Unyielding](unyielding-construct.md) and can use its [Repair Matrix](repair-matrix.md), [Hellfire Missiles](../features/actions/hellfire-missiles.md) and [Repelling Protocol](../features/actions/repelling-protocol.md).<br>• Also grants 75 [temporary hit points](../core-rules/hit-points.md).<br>• If the Steel Watcher loses these temporary hit points, he automatically uses [Terminate Bulwark Protocol](../features/actions/terminate-bulwark-protocol.md) and loses this condition.<br>• If hit by a [Flashblinder](../items/consumables/flashblinder.md), the Steel Watcher loses this condition. |
| Detonation Impending! | • This Steel Watcher is preparing to [Self-Detonate](../features/actions/self-detonate.md). |
