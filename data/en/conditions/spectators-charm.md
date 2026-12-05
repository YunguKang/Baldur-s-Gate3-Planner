---
id: spectators-charm
title_en: Spectator's Charm
section: conditions
source_url: https://bg3.wiki/wiki/Spectator's_Charm
source_revision: 447883
source_lastmod: '2026-11-28T13:54:59Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Conditions without sources
- Has status groups
- Conditions with shared stack IDs
- Conditions
uids:
- UND_SPECTATOR_CHARMED
- CHARMED
---

# Spectator's Charm

**Spectator's Charm**

- A feeble enchantment prevents this creature from attacking the spectator. Any damage could break it...

[Charmed](technical/charmed-status-group.md)

## Technical details

UID

`UND_SPECTATOR_CHARMED`

[Stack ID](../core-rules/conditions.md): `CHARMED`

[Status groups](../core-rules/status-groups.md): [SG_Charmed](https://bg3.wiki/wiki/SG_Charmed), [SG_Condition](technical/sg-condition.md), [SG_Charmed_Subtle](technical/sg-charmed-subtle.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `CHARMED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Beguiled](beguiled.md) | • This creature has been charmed by [Raphael](../creatures/raphael.md) and cannot target him with attacks or spells. |
| [Charmed](charmed.md) | • Cannot attack the spellcaster. The spellcaster has [Advantage](../core-rules/advantage.md) on [Charisma](../core-rules/abilities/charisma.md) [Checks](../core-rules/abilities.md) in dialogue. |
| [Fiendish Obeisance](fiendish-obeisance.md) | • Affected entity must obey the commands of the fiend directly controlling it. |
| Spectator's Charm | • A feeble enchantment prevents this creature from attacking the spectator. Any damage could break it... |
