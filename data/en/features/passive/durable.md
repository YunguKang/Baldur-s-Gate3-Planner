---
id: durable
title_en: Durable
section: features/passive
source_url: https://bg3.wiki/wiki/Durable
source_revision: 438922
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
- Applies to Wild Shape
uids:
- Durable
---

# Durable

**Durable** is a [passive feature](../../core-rules/passive-feature.md) granted by the [feat](../../feats/feats.md) of the same name. It causes a character to regain full HP every time they [short rest](../../core-rules/resting.md).

## Description

You regain full [hit points](../../core-rules/hit-points.md) when you [Short Rest](../../core-rules/resting.md). Your [Constitution](../../core-rules/abilities/constitution.md) score is increased by 1, to a maximum of 20.

## Technical details

UID

`Durable`

Property flags: Highlighted

## How to learn

Granted by the feats: [Durable (feat)](../../feats/feats.md)

## Bugs

- This passive's ability score increase follows the [priority order](../../core-rules/abilities.md) for capped bonuses. If uncapped bonuses have already raised the score to 20 or higher, then this passive's ability score increase is not applied.
- This passive's ability score increase applies even in [Wild Shape](../actions/wild-shape.md) and [Slayer Form](../../conditions/slayer-form.md).
