---
id: rage-boar-condition
title_en: Rage (Boar, condition)
section: conditions
source_url: https://bg3.wiki/wiki/Rage_(Boar,_condition)
source_revision: 447656
source_lastmod: '2026-11-28T13:56:32Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- Has status groups
- Has tick type
- Has stack priority
- Has status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- RAGE_BOAR
- RAGE
---

# Rage (Boar, condition)

**Rage**

- Deals an additional 2 + 1d4 [Slashing](../core-rules/damage-types/slashing.md)*[See Notes]* damage with melee attacks.
- Is [Enlarged](enlarged.md)*[See Notes]*.
- Has [Resistance](../core-rules/resistances.md) to physical damage, and [Advantage](../core-rules/advantage.md) on Strength [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md).
- Can use [Frenzied Strike (Boar)](../features/actions/frenzied-strike-boar.md).
- Rage ends early if the boar didn't attack an enemy or take damage since its last turn.

## Technical details

UID

`RAGE_BOAR`

[Stack ID](../core-rules/conditions.md): `RAGE`

[Status groups](../core-rules/status-groups.md): [SG_Rage](technical/sg-rage.md), [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[Loses duration](../core-rules/conditions.md): end of turn

[Stack priority](../core-rules/conditions.md): 0

[More properties](../core-rules/conditions.md): [UnavailableInActiveRoll](technical/status-properties-unavailableinactiveroll.md)

## Grants:

- **[Frenzied Strike](../features/actions/frenzied-strike-boar.md) (Bonus Action)**: Gore an enemy as a bonus action while in a fit of rage.

## Notes

- This condition actually incorporates the effects of [Enlarged](enlarged.md) as well which gives an unlisted +1d4 bonus to damage, +1 to size category (increases the boar to Large), and a 1.33 size multiplier.

## Bugs

- Although the tooltip for this particular condition states Rage ends early if the barbarian hasn't attacked an enemy or taken damage since their last turn, it does not.

## Sources of Rage

- [Rage (Boar)](../features/actions/rage-boar.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `RAGE`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Frenzied](frenzied.md) | • Deal an additional 2 (increased to 3 at level 9) damage with melee and improvised weapons, and when throwing objects.<br>• Also has Resistance to [physical damage](../core-rules/damage.md), and [Advantage](../core-rules/advantage.md) on Strength [checks](../core-rules/abilities.md) and [saving throws](../core-rules/saving-throws.md).<br>• Cannot cast or concentrate on [spells](../spells/spells.md). |
| [Rage](rage-condition.md) | • Deals an additional 2 (increased to 3 at level 9) damage with melee and improvised weapons, unarmed strikes, and while throwing objects.<br>• Has [resistance](../core-rules/resistances.md) to [Physical](../core-rules/damage.md) damage, and [Advantage](../core-rules/advantage.md) on Strength [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md).<br>• Cannot cast or concentrate on [Spells](../spells/spells.md). |
| Rage | • Deals an additional 2 + 1d4 [Slashing](../core-rules/damage-types/slashing.md)*[See Notes]* damage with melee attacks.<br>• Is [Enlarged](enlarged.md)*[See Notes]*.<br>• Has [Resistance](../core-rules/resistances.md) to physical damage, and [Advantage](../core-rules/advantage.md) on Strength [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md).<br>• Can use [Frenzied Strike (Boar)](../features/actions/frenzied-strike-boar.md).<br>• Rage ends early if the boar didn't attack an enemy or take damage since its last turn. |
| [Rage: Bear Heart](rage-bear-heart-condition.md) | • Deals an additional 2 (increased to 3 at level 9) damage with melee and improvised weapons, and when throwing objects.<br>• Also has [resistance](../core-rules/resistances.md) to all damage except [Psychic](../core-rules/damage-types/psychic.md) damage, and [Advantage](../core-rules/advantage.md) on Strength [checks](../core-rules/abilities.md) and [saving throws](../core-rules/saving-throws.md).<br>• Cannot cast or concentrate on [spells](../spells/spells.md). |
| [Rage: Eagle Heart](rage-eagle-heart-condition.md) | • Can use [Dash](https://bg3.wiki/wiki/Dash_(Bonus_Action)) as a [Bonus Action](../core-rules/resources.md), and foes have [Disadvantage](../core-rules/advantage.md) on [Opportunity Attacks](../features/passive/opportunity-attack.md).<br>• Deals an additional 2 (increased to 3 at level 9) damage with melee and improvised weapons, and when throwing objects.<br>• Also has [resistance](../core-rules/resistances.md) to [Physical](../core-rules/damage.md) damage, and [Advantage](../core-rules/advantage.md) on Strength [checks](../core-rules/abilities.md) and [saving throws](../core-rules/saving-throws.md).<br>• Cannot cast or concentrate on [spells](../spells/spells.md). |
| [Rage: Elk Heart](rage-elk-heart-condition.md) | • [Movement speed](../core-rules/resources.md) increased by 4.5 m (15 ft) and can use [Primal Stampede](../features/actions/primal-stampede.md).<br>• Deals an additional 2 (increased to 3 at level 9) damage with melee and improvised weapons, and when throwing objects.<br>• Also has [resistance](../core-rules/resistances.md) to [Physical](../core-rules/damage.md) damage, and [Advantage](../core-rules/advantage.md) on Strength [checks](../core-rules/abilities.md) and [saving throws](../core-rules/saving-throws.md).<br>• Cannot cast or concentrate on [spells](../spells/spells.md). |
| [Rage: Tiger Heart](rage-tiger-heart-condition.md) | • [Jump](../features/actions/jump.md) distance increased by 4.5 m (15 ft) and can use [Tiger's Bloodlust](../features/actions/tigers-bloodlust.md).<br>• Deals an additional 2 (increased to 3 at level 9) damage with melee and improvised weapons, and when throwing objects.<br>• Also has [resistance](../core-rules/resistances.md) to [Physical](../core-rules/damage.md) damage, and [Advantage](../core-rules/advantage.md) on Strength [checks](../core-rules/abilities.md) and [saving throws](../core-rules/saving-throws.md).<br>• Cannot cast or concentrate on [spells](../spells/spells.md). |
| [Rage: Wolf Heart](rage-wolf-heart-condition.md) | • Can use [Inciting Howl](../features/actions/inciting-howl.md) and allies have [Advantage](../core-rules/advantage.md) on melee [Attack Rolls](../core-rules/attacks.md) against enemies within 2 m (7 ft).<br>• Deals an additional 2 (increased to 3 at level 9) damage with melee and improvised weapons, and when throwing objects.<br>• Also has [resistance](../core-rules/resistances.md) to [Physical](../core-rules/damage.md) damage, and [Advantage](../core-rules/advantage.md) on Strength [checks](../core-rules/abilities.md) and [saving throws](../core-rules/saving-throws.md).<br>• Cannot cast or concentrate on [spells](../spells/spells.md). |
