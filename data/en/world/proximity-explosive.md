---
id: proximity-explosive
title_en: Proximity Explosive
section: world
source_url: https://bg3.wiki/wiki/Proximity_Explosive
source_revision: 430825
source_lastmod: '2026-10-25T16:24:09Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Environmental object pages with no treasure
- Environmental object pages with no model
- Environmental object pages with a portrait
- Environmental object pages with no tooltip
- Environmental object pages with no controller icon
- Environmental object pages with no icon
- Environmental object pages with galleries
- Vulnerable to Bludgeoning
- Vulnerable to Fire
- Immune to all Psychic
- Environmental objects
- Traps
---

# Proximity Explosive

## Proximity Explosive

A strong sulphurous smell emanates from this magical machine.

- In-game
- Tooltip
- Icon

### Type

[Environmental object](../core-rules/environmental-object.md)

### Subtype

[Trap](../core-rules/trap.md)

## Stats

### HP

5

## Technical

### UID

`PUZ_GEN_Proximity_Explosive_A_Copper`

### UUID

`e4186fe3-c192-47c9-9fbc-70fb85e201b5`

### Stats

`OBJ_GenericImmutableObject`

## Variant 1

### UID

`UNI_PLA_ZhentDungeon_ProximityExplosive`

### UUID

`f014efe0-b010-408e-b3b5-a17ace100d82`

### Stats

`PLA_ZhentDungeon_DroppingProximityMine`

A **Proximimty Explosive** is a unique type of [Trap](../core-rules/trap.md) located at several points in the [Zhentarim Hideout](../locations/zhentarim-basement.md) in [Act One](../quests/acts/act-one.md) of the game.

## Involvement

A Proximity Explosive is a mechanism, a unique type of a [Blast Mine](blast-mine.md), planted on the surfaces inside the huge cave under [Waukeen's Rest](../locations/waukeens-rest.md) which is used by the [Zhentarim](../lore/zhentarim.md) as a base for operations in the [Risen Road](../locations/the-risen-road.md) region. There are several such devices placed in plain sight in the hideout along wooden bridges that connect the stone cliffs. These mines might be encountered if choosing to explore the hideout while following the course of the [Find the Missing Shipment](../quests/find-the-missing-shipment.md) quest.

Proximity Explosives are already set and ready upon reaching the hideout the first time. However, if [Zarys](../creatures/zarys.md) (the first-in-command of the local Zhentarim) is convinced to let the party proceed into the hideout peacefully, the Proximity Explosives stay inactive (glowing orange).

All these mines are connected in a system that is turned on by a button at the far end of the hideout at X: 292 Y: -181 in plain sight.

Once armed, a Proximity Explosive detects anything that comes close to it (be it a party member, a character, or a creature). If no one is near, the mine by default glows green. When approached, the mine changes its color first to yellow (at about 1.5 m) and then to red (immediately adjacent). If the Proximity Explosive is still glowing red at the start of Environmental turn, it explodes, dealing 2d6 [Fire](../core-rules/damage-types/fire.md) to all nearby creatures and objects.

As with other explosive types of traps, triggering the Proximity Explosive might destroy nearby objects of use - the first to suffer are the wooden bridges these mines are placed on.

A Proximity Explosive can be disarmed with the help of DC 10 [Sleight of Hand](../core-rules/skills/sleight-of-hand.md) [Check](../core-rules/abilities.md), provided the character has a [Trap Disarm Toolkit](../items/consumables/trap-disarm-toolkit.md) in their inventory.

Also, using the arming button mentioned above for the second time renders the whole system inactive again.

After disarming, a Proximity Explosive is depicted as a bunch of inactive pieces of its shell.
