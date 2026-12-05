---
id: blacked-out
title_en: Blacked Out
section: conditions
source_url: https://bg3.wiki/wiki/Blacked_Out
source_revision: 446289
source_lastmod: '2026-11-28T13:54:59Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- Condition pages with honour properties
- Has status groups
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- TWN_DISTILLERY_DRUNK_03
- TWN_DISTILLERY_DRUNK_STATUS
---

# Blacked Out

**Blacked Out**

- Thisobald has overindulged in his own brew. He has a -5 penalty to [Armour Class](../core-rules/armour-class.md) and is [Vulnerable](../core-rules/resistances.md) to Slashing, Piercing, Bludgeoning and Thunder Damage.

[Prone](technical/prone-status-group.md), [Unconscious](technical/unconscious-status-group.md)

### Honour mode

- Thisobald is no longer Vulnerable to Slashing, Piercing, Bludgeoning and Thunder damage.

## Technical details

UID

`TWN_DISTILLERY_DRUNK_03`

[Stack ID](../core-rules/conditions.md): `TWN_DISTILLERY_DRUNK_STATUS`

[Status groups](../core-rules/status-groups.md): [SG_Prone](technical/prone-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Unconscious](technical/unconscious-status-group.md), [SG_Drunk](technical/sg-drunk.md)

[Stack priority](../core-rules/conditions.md): 3

[More properties](../core-rules/conditions.md): [ForceOverhead](technical/status-properties-forceoverhead.md)

## Condition: Recovering

**[Recovering](recovering.md)**

Duration: 1 turn

- Thisobald has had enough of his own concoctions - for now. Soon the numbness will set in once more, and the cycle will start all over again.

## Notes

- This condition will replace the [Numb](numb.md) condition.

## Creatures with Blacked Out

- [Thisobald Thorm](../creatures/thisobald-thorm.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `TWN_DISTILLERY_DRUNK_STATUS`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Blacked Out | • Thisobald has overindulged in his own brew. He has a -5 penalty to [Armour Class](../core-rules/armour-class.md) and is [Vulnerable](../core-rules/resistances.md) to Slashing, Piercing, Bludgeoning and Thunder Damage. |
| [Moderately Inebriated](moderately-inebriated.md) | • Each sip of his special brew makes Thisobald more intoxicated.<br>• He has [Disadvantage](../core-rules/advantage.md) on Charisma and Dexterity [Checks](../core-rules/abilities.md), and has started hallucinating imps. |
| [Profoundly Intoxicated](profoundly-intoxicated.md) | • Thisobald is on the verge of passing out from his heavy drinking.<br>• He has [Disadvantage](../core-rules/advantage.md) on Charisma and Dexterity [Checks](../core-rules/abilities.md), and his hallucinations continue. |
