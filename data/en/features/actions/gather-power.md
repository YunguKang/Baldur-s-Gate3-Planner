---
id: gather-power
title_en: Gather Power
section: features/actions
source_url: https://bg3.wiki/wiki/Gather_Power
source_revision: 288626
source_lastmod: '2026-11-28T13:27:31Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
uids:
- Target_Fly_Dragon_Skeletal_EnterFlightState
properties:
  Cost: Action
  Details:
  - 'Range: 30 m (100 ft)'
  - 'Recharge: Per turn'
---

# Gather Power

**Gather Power** is a unique class action available to [Ansur](../../creatures/ansur.md) that causes him to begin building up massive energy. After a 2 turn delay, he will release a devastating [Stormheart Nova](stormheart-nova.md), damaging all creatures caught in the open. This damage can be avoided by taking cover behind [Attuned Crystals](../../world/attuned-crystal.md). While charging up, Ansur has full damage [resistances](../../core-rules/resistances.md) but cannot perform any other actions.

In [Honour](../../core-rules/difficulty.md) mode, the delay is reduced to a single turn. Additionally, when Ansur is first dropped to 0 hit points in Honour mode, he will remain conscious, gain 100 [temporary hit points](../../core-rules/hit-points.md), and trigger this action again.

## Description

Take flight, land, and begin to gather power.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: 30 m (100 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_Fly_Dragon_Skeletal_EnterFlightState`

Spell flags

[IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [Invisible](../../spells/technical/invisible-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Hoarding Energy

**[Hoarding Energy](../../conditions/hoarding-energy.md)**

Duration: 2 turns

- Ansur is gathering energy while airborne and is [Resistant](../../core-rules/resistances.md) to all damage.

## Condition: Ansur's Ire

**[Ansur's Ire](../../conditions/ansurs-ire.md)**

- A storm of vicious lightning is soon to erupt - striking all standing in the open.

## How to learn

Used by creatures: [Ansur](../../creatures/ansur.md)

## Notes

- The condition [Ansur's Ire](../../conditions/ansurs-ire.md) is used as an indicator for which creatures will take damage from the [Stormheart Nova](stormheart-nova.md) released after two turns. Creatures without this condition (whether because they are out of range or behind cover), will be safe from the explosion.
- [Globe of Invulnerability](../../spells/level-6/globe-of-invulnerability.md) is an easy way to protect the entire party from this action.
