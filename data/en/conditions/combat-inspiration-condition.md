---
id: combat-inspiration-condition
title_en: Combat Inspiration (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Combat_Inspiration_(condition)
source_revision: 446390
source_lastmod: '2026-11-28T13:54:37Z'
retrieved: '2026-12-02'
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
- BARDIC_INSPIRATION_COMBAT
- BARDIC_INSPIRATION_COMBAT_D8
- BARDIC_INSPIRATION_COMBAT_D10
- BARDIC_INSPIRATION
- Interrupt_CombatInspiration_Attack
- Interrupt_CombatInspiration_Damage
- Interrupt_CombatInspiration_Damage
---

# Combat Inspiration (condition)

**Combat Inspiration**

- Can use their Bardic Inspiration to add a +1d6 bonus to their next [Attack Roll](../core-rules/attacks.md), [Ability Check](../core-rules/abilities.md), or [Saving Throw](../core-rules/saving-throws.md).
- They can also choose a +1d6 bonus to the damage their next weapon attack deals, or to their [Armour Class](../core-rules/armour-class.md) for one attack
- Bonus depends on the originating [Bard's](../classes/bard.md) level

## Technical details

UIDs

`BARDIC_INSPIRATION_COMBAT`

`BARDIC_INSPIRATION_COMBAT_D8`

`BARDIC_INSPIRATION_COMBAT_D10`

[Stack ID](../core-rules/conditions.md): `BARDIC_INSPIRATION`

[Stack priority](../core-rules/conditions.md): 0

## Passive: Valiant Roll

[Valiant Roll](../features/passive/valiant-roll.md)

Add a +1d6 bonus to your next [Ability Check](../core-rules/abilities.md).

You expend your Combat Inspiration when the effect triggers.

- Toggleable

## Reaction: Valiant Attack

[Valiant Attack](../features/actions/valiant-attack.md) (Bardic Inspiration)

Add a +1d6 bonus to your [Attack Roll](../core-rules/attacks.md).

You will expend your Combat Inspiration when the effect triggers.

- UID `Interrupt_CombatInspiration_Attack`

## Reaction: Valiant Defence

[Valiant Defence](../features/actions/valiant-defence.md) (Bardic Inspiration)

Add a +1d6 bonus to your [Saving Throw](../core-rules/saving-throws.md) or [Armour Class](../core-rules/armour-class.md).

You will expend your Combat Inspiration when the effect triggers.

- UID `Interrupt_CombatInspiration_Damage`

## Reaction: Valiant Damage

[Valiant Damage](../features/actions/valiant-damage.md) (Bardic Inspiration)

Add an additional +1d6 damage to your weapon attack.

You will expend your Combat Inspiration when the effect triggers.

- UID `Interrupt_CombatInspiration_Damage`

## Sources of Combat Inspiration

- [Combat Inspiration](../features/actions/combat-inspiration.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `BARDIC_INSPIRATION`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Bardic Inspiration](bardic-inspiration-condition.md) | • Can use their Bardic Inspiration to add a +1d6 bonus to the next [Attack Roll](../core-rules/attacks.md), [Ability Check](../core-rules/abilities.md), or [Saving Throw](../core-rules/saving-throws.md).<br>• Bonus depends on originating [Bard's](../classes/bard.md) level |
| Combat Inspiration | • Can use their Bardic Inspiration to add a +1d6 bonus to their next [Attack Roll](../core-rules/attacks.md), [Ability Check](../core-rules/abilities.md), or [Saving Throw](../core-rules/saving-throws.md).<br>• They can also choose a +1d6 bonus to the damage their next weapon attack deals, or to their [Armour Class](../core-rules/armour-class.md) for one attack<br>• Bonus depends on the originating [Bard's](../classes/bard.md) level |
| [Improved Bardic Inspiration](improved-bardic-inspiration-condition.md) | • Can use their Bardic Inspiration to add a +1d12 bonus to the next [Attack Roll](../core-rules/attacks.md), [Ability Check](../core-rules/abilities.md), or [Saving Throw](../core-rules/saving-throws.md). |
