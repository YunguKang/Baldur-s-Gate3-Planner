---
id: armour-of-agathys
title_en: Armour of Agathys
section: spells/level-1
source_url: https://bg3.wiki/wiki/Armour_of_Agathys
source_revision: 446559
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 1 Spells
- Abjuration spells
- Spells that gain benefits at higher levels
- Actions
- Sources of Cold damage
- Bugs
- Sources of Temporary HP
uids:
- Shout_ArmorOfAgathys
properties:
  Cost: Action + Level 1 Spell Slot
  'Damage: 5': 5 Cold (When hit by a melee attack)
  Details: 'Range: Self'
---

# Armour of Agathys

**Armour of Agathys** is a [level 1 abjuration spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to create a spectral armour of frost that covers the caster and their equipment. This armour provides additional [Hit Points](https://bg3.wiki/wiki/Hit_Points) to the caster and damages hostile targets while the added hit points are present.

## Description

Gain 5 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points) and deal 5 [Cold](https://bg3.wiki/wiki/Cold) damage to any creature that hits you with a melee attack.

Can only have [Temporary Hit Points](https://bg3.wiki/wiki/Hit_Points#Temporary_Hit_Points) from one source.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 5**: 5 [Cold](https://bg3.wiki/wiki/Cold) (When hit by a melee attack)
- **Details**: Range: Self

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Gain an additional 5 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points) and deal an additional 5 [Cold](https://bg3.wiki/wiki/Cold) damage per level.

## Technical details

UID

`Shout_ArmorOfAgathys`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Armour of Agathys

**[Armour of Agathys](https://bg3.wiki/wiki/Armour_of_Agathys_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- Gained 5 × spell level [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points). If hit with a melee attack, the attacker takes 5 × spell level [Cold](https://bg3.wiki/wiki/Cold) damage. This effect ends when the temporary hit points are lost.

## How to learn

Classes:

- Class level 1: [Warlock](https://bg3.wiki/wiki/Warlock) and [Draconic Bloodline](https://bg3.wiki/wiki/Draconic_Bloodline) (White/Cold Ancestry)
- Class level 6: [College of Lore](https://bg3.wiki/wiki/College_of_Lore) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

Granted by feats: [Magic Initiate: Warlock](https://bg3.wiki/wiki/Magic_Initiate:_Warlock)

Granted by items:

- [Icebite Robe](https://bg3.wiki/wiki/Icebite_Robe) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))

Other ways to learn:

- There are no scrolls available for [wizards](https://bg3.wiki/wiki/Wizard) to [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) to their spellbooks. [Scroll of Armour of Agathys](https://bg3.wiki/wiki/Scroll_of_Armour_of_Agathys) has been entirely removed from the game.

## Notes

- The [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points) from [Symbiotic Entity](https://bg3.wiki/wiki/Symbiotic_Entity) can be used to increase the temporary hit points from Armour of Agathys if the former are greater than the latter. Otherwise, most sources of temporary hit points treat this spell like any other source of temporary hit points:
  - If they are lower than the *maximum* hit points granted by Armor of Agathys, they do nothing.
  - If they are higher than the *maximum* hit points granted by Armor of Agathys, they replace the temporary hit points and end Armor of Agathys.
- The incantation for Armour of Agathys is *Mactē Virtutē*, the Latin command "honour with virtue!"
- If cast via the [Icebite Robe](https://bg3.wiki/wiki/Icebite_Robe), the spell ends if the Icebite Robe is unequipped.

## Bugs

- When upcast to either spell slot level 3 or 4, the tooltip description incorrectly references the condition applied by the spell slot level 1 version.
