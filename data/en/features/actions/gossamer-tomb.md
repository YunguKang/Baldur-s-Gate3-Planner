---
id: gossamer-tomb
title_en: Gossamer Tomb
section: features/actions
source_url: https://bg3.wiki/wiki/Gossamer_Tomb
source_revision: 443808
source_lastmod: '2026-11-28T13:27:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Class actions
- Dexterity saving throws
- Sources of Poison damage
- Bugs
- Reactions
- Legendary actions
uids:
- Projectile_FOR_SpiderQueen_SilkTomb
properties:
  Details:
  - DEX Save (Spell save DC)
  - 'Range: 30 m (100 ft)'
  - 'Recharge: Per turn'
---

# Gossamer Tomb

This page is about content exclusive to [Honour mode](https://bg3.wiki/wiki/Honour_mode).

**Gossamer Tomb** is a legendary action available to the [Phase Spider Matriarch](https://bg3.wiki/wiki/Phase_Spider_Matriarch) in [Honour mode](https://bg3.wiki/wiki/Honour_mode) that lets her entomb a creature attacking her [spiderlings](https://bg3.wiki/wiki/Phase_Spiderling) once per round, thanks to her passive feature [Legendary Action: Gossamer Tomb](https://bg3.wiki/wiki/Legendary_Action:_Gossamer_Tomb).

## Description

Entomb a creature that attacks your offspring with an [Infested](https://bg3.wiki/wiki/Infested_(Ettercap)) glob of web.

Unless removed with Fire or Acid damage, this glob of web will eventually explode, dealing 10d8 [Poison](https://bg3.wiki/wiki/Poison)*[See: Bugs]* to the entombed creature.

## Properties

Damage: 10~8010d8 [Poison](https://bg3.wiki/wiki/Poison)

- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: 30 m (100 ft)
  - Recharge: Per turn

## Technical details

UID

`Projectile_FOR_SpiderQueen_SilkTomb`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag))

## Condition: Gossamer Tomb

**[Gossamer Tomb](https://bg3.wiki/wiki/Gossamer_Tomb_(condition))**

Duration: 3 turns

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- This creature is entombed in [Infested](https://bg3.wiki/wiki/Infested_(Ettercap)) spider silk, and cannot move or take actions. Unless the silk is removed with [Acid](https://bg3.wiki/wiki/Acid) or [Fire](https://bg3.wiki/wiki/Fire) damage, it will explode, dealing 10d8 [Poison](https://bg3.wiki/wiki/Poison)*[[See: Bugs](https://bg3.wiki/wiki/Gossamer_Tomb_(condition)#Bugs)]* to the entombed creature.

## Condition: Infested (Ettercap)

**[Infested](https://bg3.wiki/wiki/Infested_(Ettercap))**

Duration: 4 turns

- Crawling with tiny spiders that deal 1d4 Piercing damage and 1d4 Poison damage each turn.
- When hit with a melee attack, the infestation spreads to the attacker. Upon death, the infestation spreads to all nearby creatures.
- Removed by [Fire](https://bg3.wiki/wiki/Fire) or [Acid](https://bg3.wiki/wiki/Acid) damage.
- Doesn't harm [ettercaps](https://bg3.wiki/wiki/Ettercap_(creature)) or spiders.

## How to learn

Used by creatures: [Phase Spider Matriarch](https://bg3.wiki/wiki/Phase_Spider_Matriarch)

## Bugs

- Due to a typo, this action deals 10d8 [Poison](https://bg3.wiki/wiki/Poison) instead of 8d10 [Poison](https://bg3.wiki/wiki/Poison) like the tooltip lists.
