---
id: beguiled
title_en: Beguiled
section: conditions
source_url: https://bg3.wiki/wiki/Beguiled
source_revision: 446249
source_lastmod: '2026-11-28T13:55:59Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Honour mode
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- LOW_RAPHAEL_CHARMED
- CHARMED
---

# Beguiled

This page is about content exclusive to [Honour mode](../core-rules/difficulty.md).

**Beguiled**

- This creature has been charmed by [Raphael](../creatures/raphael.md) and cannot target him with attacks or spells.

## Technical details

UID

`LOW_RAPHAEL_CHARMED`

[Stack ID](../core-rules/conditions.md): `CHARMED`

## Bugs

- This variant of Charmed lacks the proper [Charmed status group](technical/charmed-status-group.md), and as such will not be removed or prevented by typical means.

## Sources of Beguiled

- [Beguiling Rebuke](../spells/level-6/beguiling-rebuke.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `CHARMED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Beguiled | • This creature has been charmed by [Raphael](../creatures/raphael.md) and cannot target him with attacks or spells. |
| [Charmed](charmed.md) | • Cannot attack the spellcaster. The spellcaster has [Advantage](../core-rules/advantage.md) on [Charisma](../core-rules/abilities/charisma.md) [Checks](../core-rules/abilities.md) in dialogue. |
| [Fiendish Obeisance](fiendish-obeisance.md) | • Affected entity must obey the commands of the fiend directly controlling it. |
| [Spectator's Charm](spectators-charm.md) | • A feeble enchantment prevents this creature from attacking the spectator. Any damage could break it... |
