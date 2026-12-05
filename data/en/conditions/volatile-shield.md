---
id: volatile-shield
title_en: Volatile Shield
section: conditions
source_url: https://bg3.wiki/wiki/Volatile_Shield
source_revision: 445647
source_lastmod: '2026-11-28T13:54:43Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No status properties (temp)
- Has stack priority
- Conditions with shared stack IDs
- Conditions
- Intelligence saving throws
uids:
- TEMPORARY_HP
---

# Volatile Shield

**Volatile Shield**

- Affected entity has been granted temporary hit points by an illithid. If these are removed by incoming damage, the shield bursts, possibly [Stunning](stunned.md) nearby foes.
- The shield only bursts after all temporary hit points have been removed. This also removes the condition.
- When the shield bursts, enemies within 9 m (30 ft) are [Stunned](stunned.md) for 1 turn, unless they succeed a [DC](../core-rules/dice-rolls.md) 15 [Intelligence](../core-rules/abilities/intelligence.md) [Saving Throw](../core-rules/saving-throws.md).

## Technical details

[Stack ID](../core-rules/conditions.md): `TEMPORARY_HP`

[Stack priority](../core-rules/conditions.md): 10

## Condition: Stunned

**[Stunned](stunned.md)**

[INT](../core-rules/abilities/intelligence.md) [Save](../core-rules/saving-throws.md) ([DC](../core-rules/dice-rolls.md) 15)

- Affected creatures cannot move or take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md).
- Affected creatures automatically fail [Strength](../core-rules/abilities/strength.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md).
- Removed by [Freedom of Movement](../spells/level-4/freedom-of-movement.md), [Greater Restoration](../spells/level-5/greater-restoration.md), [Unshackling Strike](../features/actions/unshackling-strike.md).
- Attack Rolls against affected creatures have [Advantage](../core-rules/advantage.md).
- Breaks [Concentration](../core-rules/concentration.md) of target when applied

## Sources of Volatile Shield

- [Augmented Shield of Thralls](../features/illithid-powers/augmented-shield-of-thralls.md)
- [Shield of Thralls](../features/illithid-powers/shield-of-thralls.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `TEMPORARY_HP`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Armour of Agathys](armour-of-agathys-condition.md) | • Gained 5 × spell level [temporary hit points](../core-rules/hit-points.md). If hit with a melee attack, the attacker takes 5 × spell level [Cold](../core-rules/damage-types/cold.md) damage. This effect ends when the temporary hit points are lost. |
| [Bear's Endurance](bears-endurance-condition.md) | • Has [Advantage](../core-rules/advantage.md) on [Constitution](../core-rules/abilities/constitution.md) [Checks](../core-rules/abilities.md).<br>• Gain 7 [Temporary Hit Points](../core-rules/hit-points.md). |
| [Dark One's Blessing](dark-ones-blessing-condition.md) | • Gained [temporary hit points](../core-rules/hit-points.md) equal to its Charisma [modifier](../core-rules/abilities.md) and Warlock level combined. |
| [False Life](false-life-condition.md) | • Gain 7 [temporary hit points](../core-rules/hit-points.md) plus 5 additional for each spell slot level above the first. |
| [Gigantic Endurance](gigantic-endurance.md) | • Gained 27 [temporary hit points](../core-rules/hit-points.md). |
| [Heroic](heroic.md) | • Affected entity has gained 10 [temporary hit points](../core-rules/hit-points.md). |
| [Heroism](heroism-condition.md) | • Can't be [Frightened](technical/frightened-status-group.md).<br>• Receive 5 [temporary hit points](../core-rules/hit-points.md) per turn. |
| [Inspiring Resolve](inspiring-resolve.md) | • Affected entity has been fortified by courageous words, granting it [temporary hit points](../core-rules/hit-points.md). |
| [Lunar Vitality](lunar-vitality.md) | • You have 22 [temporary hit points](../core-rules/hit-points.md). While having the temporary hit points, all incoming damage is reduced by 1. |
| [Mantle of Inspiration](mantle-of-inspiration-condition.md) | • Imbued with bardic vigour and granted 5 [temporary hit points](../core-rules/hit-points.md). If hit with a melee attack, the attacker becomes [Charmed](charmed.md). |
| [Myrkul's Gift](myrkuls-gift.md) | • Gained 10 [temporary hit points](../core-rules/hit-points.md). Until it loses these temporary hit points, this creature deals an additional 1d4 [Necrotic](../core-rules/damage-types/necrotic.md) with weapon attacks and has [Resistance](../core-rules/resistances.md) to [Cold](../core-rules/damage-types/cold.md) and [Necrotic](../core-rules/damage-types/necrotic.md) damage. |
| [Rallied](rallied-endgame.md) | • The galvanising word and will of Duke Ravengard runs hot through your veins - granting you 30 temporary hit points. |
| [Rallied](rallied.md) | • Granted 8 [temporary hit points](../core-rules/hit-points.md) by a friendly combatant's rallying cry. |
| [Refreshed](refreshed.md) | • [Hit Point](https://bg3.wiki/wiki/Hit_Point) maximum increased by 10 until the next [Long Rest](../core-rules/resting.md).<br>• Turns into [Nauseated](nauseated.md) after a Long Rest or after [Auntie Ethel](../creatures/auntie-ethel.md) turns hostile. |
| [Stormheart Resolve](stormheart-resolve.md) | • This creature began [Hoarding Energy](hoarding-energy.md), gained 100 [temporary hit points](../core-rules/hit-points.md) for 1 round and lost all [Incapacitating Conditions](technical/incapacitated-status-group.md) after reviving itself. |
| [Temporary Hit Points](temporary-hit-points-10.md) | • Kept from death's door by a brief magical boost. Gained 10 [temporary hit points](../core-rules/hit-points.md). |
| [Temporary Hit Points](temporary-hit-points-drunken-cloth.md) | • Kept from death's door by a brief magical boost. Gained Constitution modifier [temporary hit points](../core-rules/hit-points.md). |
| [Temporary Hit Points](temporary-hit-points-bolstering-smite.md) | • Gained Charisma modifier [temporary hit points](../core-rules/hit-points.md) from [Bolstering Smite](../features/passive/bolstering-smite.md). |
| [Temporary Hit Points](temporary-hit-points-well-liked-and-well-fortified.md) | • Well-Liked and Well-Fortified: instead of dying, you have gained [temporary hit points](../core-rules/hit-points.md) equal to your Charisma modifier. |
| [Temporary Hit Points](temporary-hit-points-death-drinker.md) | • Kept from death's door by a brief magical boost. Gained 2d10 [temporary hit points](../core-rules/hit-points.md). |
| [Temporary Hit Points](temporary-hit-points-stirring-execution.md) | • Affected entity has gained Charisma modifier [temporary hit points](../core-rules/hit-points.md). |
| [Temporary Hit Points](temporary-hit-points-remedial-rhymes.md) | • Gained 4 [temporary hit points](../core-rules/hit-points.md). |
| [Temporary Hit Points](temporary-hit-points-elixir-of-bloodlust.md) | • Elixir of Bloodlust granted you 5 [temporary hit points](../core-rules/hit-points.md). Replaces effects from other elixirs when drunk. |
| [Temporary Hit Points](temporary-hit-points-8.md) | • Kept from death's door by a brief magical boost. Gained 8 [temporary hit points](../core-rules/hit-points.md). |
| [Temporary Hit Points](temporary-hit-points-3.md) | • Kept from death's door by a brief magical boost. Gained 3 [temporary hit points](../core-rules/hit-points.md). |
| [Temporary Hit Points](temporary-hit-points-ever-vigilant.md) | • Kept from death's door by a brief magical boost. Gained 15 [temporary hit points](../core-rules/hit-points.md). |
| [Temporary Hit Points](temporary-hit-points-15.md) | • Kept from death's door by a brief magical boost. Gained 15 [temporary hit points](../core-rules/hit-points.md). |
| [Tharchiate Vigour](tharchiate-vigour.md) | • Granted 20 [Temporary Hit Points](../core-rules/hit-points.md) by [The Tharchiate Codex's](../items/books/the-tharchiate-codex.md) enervating magic. |
| Volatile Shield | • Affected entity has been granted temporary hit points by an illithid. If these are removed by incoming damage, the shield bursts, possibly [Stunning](stunned.md) nearby foes.<br>• The shield only bursts after all temporary hit points have been removed. This also removes the condition.<br>• When the shield bursts, enemies within 9 m (30 ft) are [Stunned](stunned.md) for 1 turn, unless they succeed a [DC](../core-rules/dice-rolls.md) 15 [Intelligence](../core-rules/abilities/intelligence.md) [Saving Throw](../core-rules/saving-throws.md). |
| [Withering Barrier](withering-barrier-condition.md) | • If the affected entity is hit with a melee attack while it still has temporary hit points, it deals 1d6 [Piercing](../core-rules/damage-types/piercing.md) to creatures within 3 m (10 ft). |
