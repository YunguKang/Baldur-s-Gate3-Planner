---
id: blessed-healer
title_en: Blessed Healer
section: features/passive
source_url: https://bg3.wiki/wiki/Blessed_Healer
source_revision: 448327
source_lastmod: '2026-11-28T13:22:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- BlessedHealer
---

# Blessed Healer

**Blessed Healer** is a [Life Domain](../../classes/subclasses/life-domain.md) cleric passive feature that heals the cleric for 2 + the spell's level [Hit Points](../../core-rules/hit-points.md) whenever it heals someone other than itself.

## Description

Healing others heals you as well.

When you cast a healing spell of Level 1 or higher on another creature,*[See: Bugs]* you regain hit points equal to 2 + the spell's level.

## Technical details

UID

`BlessedHealer`

Property flags: Highlighted

Stats functor context: `OnHeal`

## How to learn

Classes:

- Class level 6: [Life Domain](../../classes/subclasses/life-domain.md)

Used by creatures:

- [Hope](../../creatures/hope.md)

## Notes

- Blessed Healer applies to spells that heal both the caster and someone else, such as [Mass Healing Word](../../spells/level-3/mass-healing-word.md).
- Healing spells that target multiple creatures heal the caster for each target that is healed.

## Bugs

- Despite what the tooltip says, Blessed Healer activates on every single source of healing attributed to the cleric, not only spells, and not only those affecting other creatures.
  - Healing spells of level 1 or higher that target only the caster trigger both [Disciple of Life](disciple-of-life.md) *and* Blessed Healer, healing for an additional 4+2×spell level.
  - Healing actions without a level, such as the [Channel Divinity](https://bg3.wiki/wiki/Channel_Divinity) [Preserve Life](../actions/preserve-life.md), the [cantrip](../../spells/lists/list-of-cantrips.md) [Selûne's Dream](../../spells/level-0/selunes-dream.md), the [paladin](../../classes/paladin.md) class action [Lay on Hands](../actions/lay-on-hands.md), and the healing from the condition [Hexblade's Curse](../../conditions/hexblades-curse-condition.md), are treated as level 0, and the caster regains 2 HP.
  - [Healing potions](https://bg3.wiki/wiki/Healing_potions) (whether consumed or thrown) as well as the effects of magic items, such as the [Ring of Regeneration](../../equipment/rings/ring-of-regeneration.md) and the [Helm of Balduran](../../equipment/headwear/helm-of-balduran.md), are treated as level 1 spells, healing the cleric for an additional 3 HP.

## Brief preview

Whenever healing another creature, regains [hit points](../../core-rules/hit-points.md) equal to 2 + the spell's level.
