---
id: after-death-do-us-part-passive-feature
title_en: After Death Do Us Part (passive feature)
section: features/passive
source_url: https://bg3.wiki/wiki/After_Death_Do_Us_Part_(passive_feature)
source_revision: 432049
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_DeathDo_Shadow_Passive
properties:
  _: 'Recharge: Long rest'
---

# After Death Do Us Part (passive feature)

**After Death Do Us Part** is a passive feature that can automatically revive the wearer but might drive them mad.

## Description

When the wearer is [Downed](../../conditions/downed.md), they rise once more with half their [Hit Points](../../core-rules/hit-points.md) restored, but are gripped by [Shadow Possession](../../conditions/shadow-possession.md).

## Properties

- **Details**

- Recharge: [Long rest](../../core-rules/resting.md)

## Technical details

UID

`MAG_DeathDo_Shadow_Passive`

Property flags: OncePerLongRest

Stats functor context: `OnDamaged`

## Condition: Shadow Possession

**[Shadow Possession](../../conditions/shadow-possession.md)**

- Affected entity is possessed by frenzied shadows and will attack the nearest creature. Its weapon attacks deal an additional 1d4 [Necrotic](../../core-rules/damage-types/necrotic.md) damage.

## How to learn

Granted by the equipment:

- [After Death Do Us Part](../../equipment/rings/after-death-do-us-part.md)

## Bugs

- When revived, the [Shadow Possession](../../conditions/shadow-possession.md) condition *should* force the affected character to spend each turn attacking the nearest creature (friend or foe). However, Shadow Possession is instantly removed from the wearer upon leaving the [Downed](../../conditions/downed.md) state.
