---
id: cunning-action-hide
title_en: 'Cunning Action: Hide'
section: features/actions
source_url: https://bg3.wiki/wiki/Cunning_Action:_Hide
source_revision: 365263
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
uids:
- Shout_Hide_BonusAction
properties:
  Cost: Bonus Action
  Details: 'Range: Self'
---

# Cunning Action: Hide

**Cunning Action: Hide** is a [Rogue](../../classes/rogue.md) class action. It allows a rogue to [Hide](../../conditions/hiding.md) from view using a bonus action.

## Description

Hide from enemies by succeeding at [Stealth](../../core-rules/skills/stealth.md) [checks](../../core-rules/abilities.md). Stick to the dark and avoid enemy sightlines. Attacking or casting a spell will reveal your location.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**: Range: Self

## Technical details

UID

`Shout_Hide_BonusAction`

Spell flags

AllowMoveAndCast, CombatLogSetSingleLineRoll, ImmediateCast, [Invisible](../../spells/technical/invisible-spell-flag.md), [Stealth](../../spells/technical/stealth-spell-flag.md), UnavailableInDialogs

## Condition: Hiding

**[Hiding](../../conditions/hiding.md)**

- Affected entity is invisible to enemies until it crosses their cone of sight.
- The entity has [Advantage](../../core-rules/advantage.md) on all [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Classes:

- Class level 2: [Rogue](../../classes/rogue.md)

## Notes

See notes for [Hide](hide.md).

## See also

- [Hide](hide.md)
- [Dread Ambusher: Hide](dread-ambusher-hide.md)
- [Shadow Arts: Hide](shadow-arts-hide.md)
