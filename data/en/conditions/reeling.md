---
id: reeling
title_en: Reeling
section: conditions
source_url: https://bg3.wiki/wiki/Reeling
source_revision: 447693
source_lastmod: '2026-11-28T13:54:22Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- Has tick type
- Has stack type
- Has stack priority
- Has status properties
- Conditions
uids:
- MAG_ATTACK_DEBUFF
- MAG_ATTACK_DEBUFF
---

# Reeling

**Reeling**

- Recovering from receiving a terrible blow or hitting a strong metal. Has a -1 penalty to [Attack Rolls](../core-rules/attacks.md) for every turn remaining.
- Reeling has a maximum Duration: 10 turns.

## Technical details

UID

`MAG_ATTACK_DEBUFF`

[Stack ID](../core-rules/conditions.md): `MAG_ATTACK_DEBUFF`

[Loses duration](../core-rules/conditions.md): end of turn

[If already applied](../core-rules/conditions.md): add to duration

[Stack priority](../core-rules/conditions.md): 1

[More properties](../core-rules/conditions.md): [MultiplyEffectsByDuration](technical/status-properties-multiplyeffectsbyduration.md)

## Notes

- All remaining stacks of Reeling are removed on the next attack made by the Reeling creature, whether or not it hits. Consequently, [Giantbreaker](../equipment/weapons/giantbreaker.md) is the only item capable of adding additional stacks; to receive Reeling from any of the [adamantine](../disambiguation/adamantine.md) items, a creature has to attack, clearing any previous stacks before gaining new ones. `MAG_ATTACK_DEBUFF` contains `"RemoveConditions" "IsAttack()"` and `"RemoveEvents" "OnAttack"`. The target of the attack makes no difference.
- If a creature has a [Multiattack](https://bg3.wiki/wiki/Multiattack) action, the attack penalty applies to all attacks in the Multiattack before the duration changes.

## Sources of Reeling

- [Adamantine Backlash](../features/passive/adamantine-backlash.md)
- [Adamantine Shield](https://bg3.wiki/wiki/Adamantine_Shield_(passive_feature))
- [Heavy Hitter](../features/passive/heavy-hitter.md)
- [Intense Adamantine Backlash](../features/passive/intense-adamantine-backlash.md)
