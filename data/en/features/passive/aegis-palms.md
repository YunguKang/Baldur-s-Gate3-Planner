---
id: aegis-palms
title_en: Aegis Palms
section: features/passive
source_url: https://bg3.wiki/wiki/Aegis_Palms
source_revision: 432048
source_lastmod: '2026-11-28T13:25:12Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Revivify_Gloves_Passive
---

# Aegis Palms

**Aegis Palms** is a passive feature that protects creatures you heal or revive.

## Description

When you heal a creature, it gains the effect of [Blade Ward](../../spells/level-0/blade-ward.md). When you [Revive](../../spells/level-3/revivify.md) a creature it gains the effect of [Death Ward](../../spells/level-4/death-ward.md).

## Technical details

UID

`MAG_Revivify_Gloves_Passive`

Stats functor context: `OnAttack`, `OnHeal`

## Condition: Blade Ward

**[Blade Ward](../../conditions/blade-ward-condition.md)**

Duration: 2 turns

- Has [Resistance](../../core-rules/damage.md) against [Bludgeoning](../../core-rules/damage-types/bludgeoning.md), [Piercing](../../core-rules/damage-types/piercing.md), and [Slashing](../../core-rules/damage-types/slashing.md) damage.

## Condition: Death Ward

**[Death Ward](../../conditions/death-ward-condition.md)**

Duration: 2 turns

- The next time damage would reduce the affected entity to 0 [Hit Points](../../core-rules/hit-points.md), it remains conscious with 1 Hit Point left.

## How to learn

Granted by the equipment:

- [The Reviving Hands](../../equipment/handwear/the-reviving-hands.md)

## Notes

- Unlike [Helm's Protection](helms-protection.md) on [Hellrider's Pride](../../equipment/handwear/hellriders-pride.md), the Aegis Palms *does* apply [Blade Ward](../../spells/level-0/blade-ward.md) if the caster heals themselves.

## Bugs

- Aegis Palms does not apply Death Ward when Revivify is cast on an already dead ally. Casting it on an ally who is downed, but not yet dead, does apply Death Ward.
- The version of [Death Ward](../../spells/level-4/death-ward.md) granted by Aegis Palms uniquely is not lost upon being triggered. There is no limit to the number of times it can be triggered during its 2 turn duration.
