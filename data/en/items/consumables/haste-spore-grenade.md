---
id: haste-spore-grenade
title_en: Haste Spore Grenade
section: items/consumables
source_url: https://bg3.wiki/wiki/Haste_Spore_Grenade
source_revision: 419358
source_lastmod: '2026-11-24T21:00:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Grenades
- Uncommon items
uids:
- ALCH_Solution_Grenade_SporesHaste
- 6008231b-9f5a-44f6-8050-14586b7626fd
- ALCH_Solution_Grenade_SporesHaste
---

# Haste Spore Grenade

Haste Spore Grenade is a [Consumable](consumables.md) ([Grenade](grenades.md)) item which can be [thrown](../../features/actions/throw.md).

An alchemical concoction practically buzzing with potential energy.

## Properties

- [Grenades](grenades.md)
- Single Use
- Rarity: Uncommon
- Weight: 0.3 kg (0.6 lb)
- Price: 25 gp
- UID `ALCH_Solution_Grenade_SporesHaste` UUID `6008231b-9f5a-44f6-8050-14586b7626fd` Stats `ALCH_Solution_Grenade_SporesHaste`

### Effect

[Action](../../core-rules/resources.md)

- Explodes in a cloud of invigorating energy
  - Range: 18 m (60 ft)
  - Creates area: Haste Spores

## Area: Haste Spores

**[Haste Spores](../../core-rules/surfaces/haste-spores-cloud.md)**Duration: 3 turnsAoE: 2 m (7 ft) Radius Creatures have a +2 bonus to [Armour Class](../../core-rules/armour-class.md), [Advantage](../../core-rules/advantage.md) on Dexterity [Saving Throws](../../core-rules/saving-throws.md), their [movement speed](../../core-rules/resources.md) is doubled, and they can take one additional [action](../../core-rules/resources.md) per turn. Type: [Cloud](../../core-rules/areas.md) Condition: Haste Spores **[Haste Spores](../../conditions/haste-spores-condition.md)**Duration: 1 turn • Affected entity has a +2 bonus to [Armour Class](../../core-rules/armour-class.md), [Advantage](../../core-rules/advantage.md) on [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md), its [Movement Speed](../../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](../../conditions/haste-spores-condition.md)]* and it can take one additional [Action](../../core-rules/resources.md) per turn.

## Where to find

- Crafted via [Alchemy](../../core-rules/alchemy.md) by combining [Sublimate of Haste Spores](../other/sublimate-of-haste-spores.md) (procured from [Hastening Spores](../other/hastening-spores.md)) and any [Essence](../../core-rules/alchemy.md)
- Given by [Spaw](../../creatures/spaw.md)

## Notes

- Although the [Haste Spores](../../core-rules/surfaces/haste-spores-cloud.md) area created by throwing this grenade lasts three turns, the [Haste Spores](../../conditions/haste-spores-condition.md) condition created by walking through it lasts just 1 turn[*verify*] unless renewed by leaving and re-entering the area again before it dissipates.
  - Although functionally similar to [Haste](../../spells/level-3/haste.md), when the [Haste Spores](../../conditions/haste-spores-condition.md) condition from this item expires, users are not left [Lethargic](../../conditions/lethargic.md).
  - The price of a Haste Spore Grenade is 5 higher than that a Potion of Speed.
- To obtain this item from Spaw, the party must agree to help kill the duergar invaders the first time they speak with him by selecting, *"Sure, I can handle those duergar nearby."*, as the flag `UND_MyconidCircle_SovereignOfferedSpores` is only set for this line of dialogue. Asking Spaw about animating corpses (*"What in the hells did you do to that corpse?"*), going back to the previous dialogue tree (*"Let's talk about something else."*), and then agreeing to help (*"I'll cleanse the rot. Those duergar near the lake will die."*) does not award the grenades since it does not set the flag.
