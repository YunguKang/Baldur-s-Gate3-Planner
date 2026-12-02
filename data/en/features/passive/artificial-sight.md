---
id: artificial-sight
title_en: Artificial Sight
section: features/passive
source_url: https://bg3.wiki/wiki/Artificial_Sight
source_revision: 432082
source_lastmod: '2026-11-28T13:26:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Watcher_Helmet_Darkvision_Passive
---

# Artificial Sight

**Artificial Sight** is a passive feature which lets the user see even when blinded.

## Description

The wearer can see in the dark up to 12 m (40 ft) and cannot be [Blinded](../../conditions/blinded.md).

## Technical details

UID

`MAG_Watcher_Helmet_Darkvision_Passive`

Stats functor context: `OnEquip`

## How to learn

Granted by the equipment:

- [Steel Watcher Helmet](../../equipment/headwear/steelwatcher-helmet.md)

## Notes

- Artificial Sight blocks any condition under the [Blinded](../../conditions/technical/blinded-status-group.md) status group, not just Blinded.

## Bugs

- Artificial Sight does not provide the cone of light one would otherwise get by obtaining the Darkvision effect from a different source, such as a spell or having the passive innately through race. It also allows the wearer to see through [magical darkness](../../core-rules/surfaces/darkness-cloud.md), despite not stating such in the description.
