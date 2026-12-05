---
id: charmed
title_en: Charmed
section: conditions
source_url: https://bg3.wiki/wiki/Charmed
source_revision: 442370
source_lastmod: '2026-11-28T13:54:04Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Has tick type
- Conditions with shared stack IDs
- Conditions
uids:
- CHARMED
- CHARMED
---

# Charmed

> "Charmed" redirects here. For the group of conditions, see [Charmed (status group)](technical/charmed-status-group.md). For the condition granted by Charm Animals and Plants, see [Charmed (Charm Animals and Plants)](charmed-charm-animals-and-plants.md).

**Charmed**

- Cannot attack the spellcaster. The spellcaster has [Advantage](../core-rules/advantage.md) on [Charisma](../core-rules/abilities/charisma.md) [Checks](../core-rules/abilities.md) in dialogue.

[Charmed](technical/charmed-status-group.md)

## Technical details

UID

`CHARMED`

[Stack ID](../core-rules/conditions.md): `CHARMED`

[Status groups](../core-rules/status-groups.md): [SG_Charmed](https://bg3.wiki/wiki/SG_Charmed), [SG_Condition](technical/sg-condition.md), [SG_Charmed_Subtle](technical/sg-charmed-subtle.md)

[Loses duration](../core-rules/conditions.md): start of turn

## Notes

- The condition is removed if the creature is attacked by the source of it. I.e., the spellcaster who charmed the creature.
- The flag [IsHarmful](../spells/technical/isharmful-spell-flag.md) is checked to determine this. Some spells may apply damage while lacking that flag, which causes Charmed not to be removed.

## Sources of Charmed

- [Scroll of Animal Friendship](../items/consumables/scroll-of-animal-friendship.md)
- [Scroll of Charm Person](../items/consumables/scroll-of-charm-person.md)
- [Instinctive Charm](../features/passive/instinctive-charm.md)
- [Mantle of Inspiration](../features/passive/mantle-of-inspiration-passive-feature.md)
- [Animal Friendship](../spells/level-1/animal-friendship.md)
- [Charm Person](../spells/level-1/charm-person.md)
- [Fey Presence: Beguiling](../features/actions/fey-presence-beguiling.md)
- [Fiendish Charm](../spells/level-1/fiendish-charm.md)
- [Mantle of Inspiration](../features/actions/mantle-of-inspiration.md)
- [Panache](../features/actions/panache.md)
- [Tadpole Charm](../features/illithid-powers/tadpole-charm.md)
- [Umberlee's Praise](../spells/level-2/umberlees-praise.md)
- [Arcane Shot: Beguiling Arrow](../features/actions/arcane-shot-beguiling-arrow.md)

## Creatures with Charmed

- [Jaryd](../creatures/jaryd.md)
- [Merony](../creatures/merony.md)
- [Reklan](../creatures/reklan.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `CHARMED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Beguiled](beguiled.md) | • This creature has been charmed by [Raphael](../creatures/raphael.md) and cannot target him with attacks or spells. |
| Charmed | • Cannot attack the spellcaster. The spellcaster has [Advantage](../core-rules/advantage.md) on [Charisma](../core-rules/abilities/charisma.md) [Checks](../core-rules/abilities.md) in dialogue. |
| [Fiendish Obeisance](fiendish-obeisance.md) | • Affected entity must obey the commands of the fiend directly controlling it. |
| [Spectator's Charm](spectators-charm.md) | • A feeble enchantment prevents this creature from attacking the spectator. Any damage could break it... |
