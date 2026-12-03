---
id: scroll-of-sleep
title_en: Scroll of Sleep
section: items/consumables
source_url: https://bg3.wiki/wiki/Scroll_of_Sleep
source_revision: 422915
source_lastmod: '2026-11-26T21:47:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Scrolls
- Common items
uids:
- LOOT_SCROLL_Sleep
- 2ce88bf0-fe06-46bd-b71e-18bc6dc8eb9d
- OBJ_Scroll_Sleep
---

# Scroll of Sleep

**Scroll of Sleep** is a single-use scroll that allows the user to cast [Sleep](../../spells/level-1/sleep.md) as an action.

## Properties

- [Scrolls](scrolls.md)
- Single Use
- Rarity: Common
- Weight: 0.02 kg (0.04 lb)
- Price: 40 gp
- UID `LOOT_SCROLL_Sleep` UUID `2ce88bf0-fe06-46bd-b71e-18bc6dc8eb9d` Stats `OBJ_Scroll_Sleep`

### Effect

[Action](../../core-rules/resources.md)

- Inflicts [Sleeping](../../conditions/sleeping.md) on targets up to a combined **24 Hit Points**.*[See: Bugs]*
  - Range: 18 m (60 ft)

## Condition: Sleeping

**[Sleeping](../../conditions/sleeping.md)**

Duration: 2 turns

- A sleeping creature cannot move or act.
- Moreover, the creature automatically fails [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md), and any attack that hits the creature is a [critical hit](../../core-rules/critical-hit.md) if the attacker is within 1.5 m (5 ft) of the creature.
- Removed by taking damage, becoming [Wet](../../conditions/wet.md), receiving [Help](../../features/actions/help.md) or being [Shoved](../../features/actions/shove.md).

## Where to find

- Sold by traders, found in containers, and carried by enemies

## Bugs

- When cast via scroll using the keyboard and mouse UI, Sleep *requires* targets totaling 24 hit points; as enemies cannot be selected twice, and allies are not targetable, this scroll might be difficult to use.
