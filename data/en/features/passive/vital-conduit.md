---
id: vital-conduit
title_en: Vital Conduit
section: features/passive
source_url: https://bg3.wiki/wiki/Vital_Conduit
source_revision: 447717
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Gish_TempHPWhileConcentrating_Boots_Passive
---

# Vital Conduit

**Vital Conduit** is a passive feature that provides bonus healing when casting a concentration spell.

## Description

Grants the wearer 8 [temporary hit points](../../core-rules/hit-points.md) when they cast a [Spell](../../spells/spells.md) that requires [Concentration](../../core-rules/concentration.md).

Can only have temporary hit points from one source.

## Technical details

UID

`MAG_Gish_TempHPWhileConcentrating_Boots_Passive`

Stats functor context: `OnCast`

## Condition: Temporary Hit Points (8)

**[Temporary Hit Points](https://bg3.wiki/wiki/Temporary_Hit_Points_(8))**

- Kept from death's door by a brief magical boost. Gained 8 [temporary hit points](../../core-rules/hit-points.md).

## How to learn

Granted by the equipment:

- [Vital Conduit Boots](../../equipment/footwear/vital-conduit-boots.md)

## Notes

- **Vital Conduit** is triggered even by casting concentration cantrips, like [True Strike](../../spells/level-0/true-strike.md) or [Resistance](../../spells/level-0/resistance-cantrip.md).
- Vital Conduit is not triggered by most concentrations spells allowing free recast. Tested with: [Hex](../../spells/level-1/hex.md), [Hunter's Mark](../../spells/level-1/hunters-mark.md), [Moonbeam](../../spells/level-2/moonbeam.md), [Heat Metal](../../spells/level-2/heat-metal.md), [Call Lightning](../../spells/level-3/call-lightning.md) and [Vampiric Touch](../../spells/level-3/vampiric-touch.md).
- The exception known to trigger this ability multiple times is [Cloudkill](../../spells/level-5/cloudkill.md). It is possible to move the cloud every turn without expending spell slots and trigger this ability.
