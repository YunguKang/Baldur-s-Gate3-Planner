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

**Blessed Healer** is a [Life Domain](https://bg3.wiki/wiki/Life_Domain) cleric passive feature that heals the cleric for 2 + the spell's level [Hit Points](https://bg3.wiki/wiki/Hit_points) whenever it heals someone other than itself.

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

- Class level 6: [Life Domain](https://bg3.wiki/wiki/Life_Domain)

Used by creatures:

- [Hope](https://bg3.wiki/wiki/Hope)

## Notes

- Blessed Healer applies to spells that heal both the caster and someone else, such as [Mass Healing Word](https://bg3.wiki/wiki/Mass_Healing_Word).
- Healing spells that target multiple creatures heal the caster for each target that is healed.

## Bugs

- Despite what the tooltip says, Blessed Healer activates on every single source of healing attributed to the cleric, not only spells, and not only those affecting other creatures.
  - Healing spells of level 1 or higher that target only the caster trigger both [Disciple of Life](https://bg3.wiki/wiki/Disciple_of_Life) *and* Blessed Healer, healing for an additional 4+2×spell level.
  - Healing actions without a level, such as the [Channel Divinity](https://bg3.wiki/wiki/Channel_Divinity) [Preserve Life](https://bg3.wiki/wiki/Preserve_Life), the [cantrip](https://bg3.wiki/wiki/Cantrip) [Selûne's Dream](https://bg3.wiki/wiki/Sel%C3%BBne%27s_Dream), the [paladin](https://bg3.wiki/wiki/Paladin) class action [Lay on Hands](https://bg3.wiki/wiki/Lay_on_Hands), and the healing from the condition [Hexblade's Curse](https://bg3.wiki/wiki/Hexblade%27s_Curse_(condition)), are treated as level 0, and the caster regains 2 HP.
  - [Healing potions](https://bg3.wiki/wiki/Healing_potions) (whether consumed or thrown) as well as the effects of magic items, such as the [Ring of Regeneration](https://bg3.wiki/wiki/Ring_of_Regeneration) and the [Helm of Balduran](https://bg3.wiki/wiki/Helm_of_Balduran), are treated as level 1 spells, healing the cleric for an additional 3 HP.

## Brief preview

Whenever healing another creature, regains [hit points](https://bg3.wiki/wiki/Hit_points) equal to 2 + the spell's level.
