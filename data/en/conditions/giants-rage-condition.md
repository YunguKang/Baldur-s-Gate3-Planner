---
id: giants-rage-condition
title_en: Giant's Rage (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Giant's_Rage_(condition)
source_revision: 435552
source_lastmod: '2026-11-28T13:56:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
- Patch 8 content
uids:
- RAGE_GIANT
- SIZE
---

# Giant's Rage (condition)

**Giant's Rage**

- [Raging](rage-condition.md) and increased in [size](../core-rules/creature-size.md). Deals an additional 2 damage (increased to 3 at barbarian level 9) with melee and improvised weapons,*[See Notes]* and 4 damage (increased to 6 at barbarian level 9) when throwing objects.

- Also has [resistance](../core-rules/resistances.md) to [Physical](../core-rules/damage.md) damage and [Advantage](../core-rules/advantage.md) on Strength [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md).

- Cannot cast or concentrate on [spells](../spells/spells.md).

Rage ends early if the barbarian hasn't attacked an enemy or taken damage since their last turn.

## Technical details

UID

`RAGE_GIANT`

[Stack ID](../core-rules/conditions.md): `SIZE`

[Status groups](../core-rules/status-groups.md): [SG_Rage](technical/sg-rage.md), [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[Loses duration](../core-rules/conditions.md): end of turn

[Stack priority](../core-rules/conditions.md): 99

[More properties](../core-rules/conditions.md): [UnavailableInActiveRoll](technical/status-properties-unavailableinactiveroll.md)

## Grants:

- **[End Rage](../features/actions/end-rage.md) (Bonus Action)**: Use a bonus action to end your Rage.

## Notes

- The damage bonus of 2-3 affects unarmed attacks as well, just as it does for normal [Rage](rage-condition.md).
- This condition increases a creature's size by one category and removes any other conditions with the same stack ID, such as [Enlarged](enlarged.md). However, it can stack with an [Elixir of The Colossus](elixir-of-the-colossus-condition.md) to increase a creature's size by two categories.
  - Notably, this is the only condition with stack ID `SIZE` that stacks with an Elixir of the Colossus in [Honour Mode](../core-rules/difficulty.md).

## Sources of Giant's Rage

- [Giant's Rage](../features/actions/giants-rage.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `SIZE`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Enlarged](enlarged-duergar.md) | • [Size](https://bg3.wiki/wiki/Creature_Size) is increased.<br>• Weapon attacks deal **1d4** more damage. Has [Advantage](../core-rules/advantage.md) on [Strength](../core-rules/abilities/strength.md) [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md). |
| [Enlarged](enlarged.md) | • [Size](../core-rules/creature-size.md) is increased.<br>• Weapon attacks deal **1d4** more damage. Has [Advantage](../core-rules/advantage.md) on [Strength](../core-rules/abilities/strength.md) [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md). |
| [Enlarged](enlarged-size-instability.md) | • [Size](../core-rules/creature-size.md) is increased.<br>• Weapon attacks deal **1d4** more damage. Has [Advantage](../core-rules/advantage.md) on [Strength](../core-rules/abilities/strength.md) [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md). |
| [Frenzied Spores](frenzied-spores.md) | • Glut has increased hit points and [Strength](../core-rules/abilities/strength.md).*[[See Notes](frenzied-spores.md)]* It has access to more spore spells. |
| [Giant Form](giant-form-condition.md) | • Affected entity's [size](../core-rules/creature-size.md) is increased. Its weapon attacks deal an additional 1d6 damage. It gains 27 [temporary hit points](../core-rules/hit-points.md), and has [Advantage](../core-rules/advantage.md) on Strength [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md). |
| Giant's Rage | • [Raging](rage-condition.md) and increased in [size](../core-rules/creature-size.md). Deals an additional 2 damage (increased to 3 at barbarian level 9) with melee and improvised weapons,*[See Notes]* and 4 damage (increased to 6 at barbarian level 9) when throwing objects. • Also has [resistance](../core-rules/resistances.md) to [Physical](../core-rules/damage.md) damage and [Advantage](../core-rules/advantage.md) on Strength [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md). • Cannot cast or concentrate on [spells](../spells/spells.md). |
| [Reduced](reduced.md) | • [Size](../core-rules/creature-size.md) is reduced.<br>• Weapon attacks deal **1d4** less damage, and the affected entity has [Disadvantage](../core-rules/advantage.md) on [Strength](../core-rules/abilities/strength.md) [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md).<br>• [Carrying capacity](../core-rules/carrying-capacity.md) is also reduced by 25%. |
| [Reduced](reduced-size-instability.md) | • [Size](../core-rules/creature-size.md) is reduced.<br>• Weapon attacks deal **1d4** less damage. Has [Disadvantage](../core-rules/advantage.md) on [Strength](../core-rules/abilities/strength.md) [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md).<br>• [Carrying Capacity](../core-rules/carrying-capacity.md) is reduced by 25% |
| [Reduced](reduced-duergar.md) | • [Size](../core-rules/creature-size.md) is reduced.<br>• [Armour Class](../core-rules/armour-class.md) increased by 5<br>• Has [Disadvantage](../core-rules/advantage.md) on [Strength](../core-rules/abilities/strength.md) [Checks](../core-rules/abilities.md) and Strength [Saving Throws](../core-rules/saving-throws.md).<br>• Weapon attacks deal **1d4** less damage. |
