---
id: wet
title_en: Wet
section: conditions
source_url: https://bg3.wiki/wiki/Wet
source_revision: 445688
source_lastmod: '2026-11-28T13:54:17Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- Has status groups
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- WET
---

# Wet

**Wet**

- [Immune](../core-rules/resistances.md) to [Burning](burning.md) and [Wild Magic: Burning](wild-magic-burning-condition.md).
- [Resistant](../core-rules/resistances.md) to [Fire](../core-rules/damage-types/fire.md) damage.
- [Vulnerable](../core-rules/resistances.md) to [Lightning](../core-rules/damage-types/lightning.md) and [Cold](../core-rules/damage-types/cold.md) damage.

## Technical details

[Stack ID](../core-rules/conditions.md): `WET`

[Status groups](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md)

[Stack priority](../core-rules/conditions.md): 10

[More properties](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md)

## Notes

- If a already [Chilled](chilled.md) creature is made Wet, both conditions are replaced with [Frozen](frozen.md).
- Wet entities who are resistant to [Lightning](../core-rules/damage-types/lightning.md) or [Cold](../core-rules/damage-types/cold.md) damage have their resistances negated instead of becoming vulnerable.
- Becoming wet breaks normal [invisibility](invisible.md) immediately.
- Wet washes off any blood and dirt that has accumulated on characters and their armour.
- Wet removes any [coating](../items/consumables/coatings.md) from the character's equipped weapons.

## Sources of Wet

- [Deep Water](../core-rules/surfaces/deep-water.md)
- [Electrified Steam](../core-rules/surfaces/electrified-steam.md)
- [Steam Cloud](../core-rules/surfaces/steam-cloud.md)
- [Carafe of Water](../items/other/carafe-of-water.md)
- [Decanter of Nearly Endless Water](../items/other/decanter-of-nearly-endless-water.md)
- [Reverse Rain Cloak](../equipment/cloaks/reverse-rain-cloak.md)
- [Water](../items/other/water.md)
- [The Water Caller](../features/passive/the-water-caller.md)
- [Create Water](../spells/level-1/create-water.md)
- [Create Water (variant)](../spells/level-1/create-water-variant.md)
- [Incongruent Splash](../spells/level-1/incongruent-splash.md)
- [Minor Conjuration: Create Water](../features/actions/minor-conjuration-create-water.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `WET`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Corrosive Spit: Dissolved](corrosive-spit-dissolved.md) | • Affected entity's [Armour Class](../core-rules/armour-class.md) has been reduced by 5. The spit can be removed with water. |
| [Corrosive Spit: Dissolving](corrosive-spit-dissolving-2.md) | • Takes 1d10 [Acid](../core-rules/damage-types/acid.md) damage per turn.<br>• Affected entity's [Armour Class](../core-rules/armour-class.md) has been reduced by 2. The spit will keep eating away at its defences, further reducing its Armour Class, unless it is washed away with water. |
| [Corrosive Spit: Dissolving](corrosive-spit-dissolving-4.md) | • Takes 1d10 [Acid](../core-rules/damage-types/acid.md) damage per turn.<br>• Affected entity's [Armour Class](../core-rules/armour-class.md) has been reduced by 4. The spit will keep eating away at its defences, further reducing its Armour Class, unless it is washed away with water. |
| [Corrosive Spit: Dissolving](corrosive-spit-dissolving-3.md) | • Takes 1d10 [Acid](../core-rules/damage-types/acid.md) damage per turn.<br>• Affected entity's [Armour Class](../core-rules/armour-class.md) has been reduced by 3. The spit will keep eating away at its defences, further reducing its Armour Class, unless it is washed away with water. |
| [Corrosive Spit: Dissolving](corrosive-spit-dissolving-1.md) | • Takes 1d10 [Acid](../core-rules/damage-types/acid.md) damage per turn.<br>• Affected entity's [Armour Class](../core-rules/armour-class.md) has been reduced by 1. The spit will keep eating away at its defences, further reducing its Armour Class, unless it is washed away with water. |
| [Drenched](drenched.md) | • Your melee attacks inflict Wet on the target. |
| Wet | • [Immune](../core-rules/resistances.md) to [Burning](burning.md) and [Wild Magic: Burning](wild-magic-burning-condition.md).<br>• [Resistant](../core-rules/resistances.md) to [Fire](../core-rules/damage-types/fire.md) damage.<br>• [Vulnerable](../core-rules/resistances.md) to [Lightning](../core-rules/damage-types/lightning.md) and [Cold](../core-rules/damage-types/cold.md) damage. |
