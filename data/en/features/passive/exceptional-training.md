---
id: exceptional-training
title_en: Exceptional Training
section: features/passive
source_url: https://bg3.wiki/wiki/Exceptional_Training
source_revision: 432523
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- ExceptionalTraining
---

# Exceptional Training

**Exceptional Training** is a [Beast Master](../../classes/subclasses/beast-master.md) Ranger passive feature that enhances your companion. They can now take several common actions as bonus actions.

## Description

Your summoned companions can now [Dash](../actions/dash-bonus-action.md), [Disengage](../actions/disengage-bonus-action.md), and [Help](../actions/help-bonus-action.md) as a [Bonus Action](../../core-rules/resources.md).

## Technical details

UID

`ExceptionalTraining`

Property flags: Highlighted

## How to learn

Classes:

- Class level 7: [Beast Master](../../classes/subclasses/beast-master.md)

Used by creatures:

- [Aranea Aculeata](../../creatures/aranea-aculeata.md), [Corvus Celer](../../creatures/corvus-celer.md), [Funglesby](../../creatures/funglesby.md), [Lupus Optumus](../../creatures/lupus-optumus.md), [Sharran Spider](../../creatures/sharran-spider.md), [Sharran Wolf](../../creatures/sharran-wolf.md), [Sharran Wolf (Viconia)](../../creatures/sharran-wolf-viconia.md), [Ursa Ingens](../../creatures/ursa-ingens.md), [Verres Calamitosus](../../creatures/verres-calamitosus.md)

## Bugs

- If a companion uses [Dash (bonus action)](../actions/dash-bonus-action.md) first then that companion will *not* be able to use (the standard version of) [Dash](../actions/dash.md) after. However, if a companion uses [Dash](../actions/dash.md) first then they *will* be able to use [Dash (bonus action)](../actions/dash-bonus-action.md) after. This is because companions use a version of Dash unique to NPCs (`Shout_Dash_NPC`) which is unusable when the creature is already affected by the [Dash](../../conditions/dash-condition.md) condition.

## Brief preview

Can [Dash](../actions/dash-bonus-action.md), [Disengage](../actions/disengage-bonus-action.md), and [Help](../actions/help-bonus-action.md) with bonus actions.
