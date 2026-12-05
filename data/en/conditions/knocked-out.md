---
id: knocked-out
title_en: Knocked Out
section: conditions
source_url: https://bg3.wiki/wiki/Knocked_Out
source_revision: 446932
source_lastmod: '2026-11-28T13:54:27Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No status properties (temp)
- Has stack priority
- Conditions with shared stack IDs
- Conditions
uids:
- KNOCKED_OUT_PERMANENTLY
- KNOCKED_OUT_PLAYERINFO
---

# Knocked Out

> Not to be confused with [Knocked Out (Temporary)](knocked-out-temporary.md)

**Knocked Out**

- The affected entity which was permanently [hostile](../core-rules/hostile.md) before cannot [move](../core-rules/resources.md) or take [actions](../core-rules/resources.md), [bonus actions](../core-rules/resources.md) or [reactions](../core-rules/resources.md).

## Technical details

UID

`KNOCKED_OUT_PERMANENTLY`

[Stack ID](../core-rules/conditions.md): `KNOCKED_OUT_PLAYERINFO`

[Stack priority](../core-rules/conditions.md): 1

## Sources of Knocked Out

- [Knock Unconscious](../features/actions/knock-unconscious.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `KNOCKED_OUT_PLAYERINFO`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Knocked Out | • The affected entity which was permanently [hostile](../core-rules/hostile.md) before cannot [move](../core-rules/resources.md) or take [actions](../core-rules/resources.md), [bonus actions](../core-rules/resources.md) or [reactions](../core-rules/resources.md). |
| [Knocked Out](knocked-out-temporary.md) | • The affected entity which was [Temporarily Hostile](temporarily-hostile.md) before cannot [move](../core-rules/resources.md) or take [actions](../core-rules/resources.md), [bonus actions](../core-rules/resources.md) or [reactions](../core-rules/resources.md).<br>• The affected entity regains consciousness after a [Long Rest](../core-rules/resting.md). |
