---
id: fiendish-obeisance
title_en: Fiendish Obeisance
section: conditions
source_url: https://bg3.wiki/wiki/Fiendish_Obeisance
source_revision: 446718
source_lastmod: '2026-11-28T13:56:38Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Conditions without sources
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- LOW_IRONTHRONE_MIZORA_FIENDISHCHARM
- CHARMED
---

# Fiendish Obeisance

**Fiendish Obeisance**

- Affected entity must obey the commands of the fiend directly controlling it.

[Charmed](technical/charmed-status-group.md)

## Technical details

UID

`LOW_IRONTHRONE_MIZORA_FIENDISHCHARM`

[Stack ID](../core-rules/conditions.md): `CHARMED`

[Status groups](../core-rules/status-groups.md): [SG_Charmed](https://bg3.wiki/wiki/SG_Charmed), [SG_Condition](technical/sg-condition.md), [SG_Charmed_Subtle](technical/sg-charmed-subtle.md)

[More properties](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `CHARMED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Beguiled](beguiled.md) | • This creature has been charmed by [Raphael](../creatures/raphael.md) and cannot target him with attacks or spells. |
| [Charmed](charmed.md) | • Cannot attack the spellcaster. The spellcaster has [Advantage](../core-rules/advantage.md) on [Charisma](../core-rules/abilities/charisma.md) [Checks](../core-rules/abilities.md) in dialogue. |
| Fiendish Obeisance | • Affected entity must obey the commands of the fiend directly controlling it. |
| [Spectator's Charm](spectators-charm.md) | • A feeble enchantment prevents this creature from attacking the spectator. Any damage could break it... |
