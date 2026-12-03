---
id: awaken-crawling-claws
title_en: Awaken Crawling Claws
section: features/actions
source_url: https://bg3.wiki/wiki/Awaken_Crawling_Claws
source_revision: 286233
source_lastmod: '2026-11-28T13:28:27Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bugs
- Summoning actions
uids:
- Shout_HAV_FlamingSpy_SummonHands
properties:
  Details:
  - 'Range: Self'
  - 'AoE: 12 m (40 ft) Radius'
  - 'Recharge: Per combat'
---

# Awaken Crawling Claws

**Awaken Crawling Claws** is a [class action](../../core-rules/actions.md) used by [Flaming Fist Marcus](https://bg3.wiki/wiki/Flaming_Fist_Marcus) if he gets discovered by inhabitants of [Last Light Inn](../../locations/last-light-inn.md).

## Description

Awaken long-buried Crawling Claws to do the Absolute's bidding. In the same breath, [Stun](../../conditions/stunned.md) enemies within 12 m (40 ft).

## Properties

- **Details**
  - Range: Self
  - AoE: 12 m (40 ft) Radius
  - Recharge: Per combat

## Technical details

UID

`Shout_HAV_FlamingSpy_SummonHands`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Creature: Crawling Claw

| [STR](../../core-rules/abilities/strength.md) **13** (+1) | [DEX](../../core-rules/abilities/dexterity.md) **14** (+2) | [CON](../../core-rules/abilities/constitution.md) **11** | [INT](../../core-rules/abilities/intelligence.md) **5** (-3) | [WIS](../../core-rules/abilities/wisdom.md) **10** | [CHA](../../core-rules/abilities/charisma.md) **4** (-3) |
|---|---|---|---|---|---|
| Hit Points | Hit Points | Hit Points | 4 | 4 | 4 |
| Armour Class | Armour Class | Armour Class | 14 | 14 | 14 |
| Movement Speed | Movement Speed | Movement Speed | 6 m (20 ft) | 6 m (20 ft) | 6 m (20 ft) |
| Size | Size | Size | Tiny | Tiny | Tiny |

- **[Claws](claws-crawling-claw.md) (Action)**: Lash out with deadly claws.

## Condition: Stunned

**[Stunned](../../conditions/stunned.md)**

Duration: 3 turns

- Affected creatures cannot move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Affected creatures automatically fail [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by [Freedom of Movement](../../spells/level-4/freedom-of-movement.md), [Greater Restoration](../../spells/level-5/greater-restoration.md), [Unshackling Strike](unshackling-strike.md).
- Attack Rolls against affected creatures have [Advantage](../../core-rules/advantage.md).
- Breaks [Concentration](../../core-rules/concentration.md) of target when applied

## How to learn

Used by creatures: [Flaming Fist Marcus](https://bg3.wiki/wiki/Flaming_Fist_Marcus)

## Notes

- The party cannot be stunned by this action, though any summons will be affected.
- Summons 12 [Crawling Claws](https://bg3.wiki/wiki/Crawling_Claw) each granting 50xp.

## Bugs

- The in-game description says this action stuns enemies within 4 m (13 ft), but the radius is significantly larger at 12 m (40 ft).
