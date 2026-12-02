---
id: shadow-blade
title_en: Shadow Blade
section: spells/level-2
source_url: https://bg3.wiki/wiki/Shadow_Blade
source_revision: 446661
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Illusion spells
- Spells that gain benefits at higher levels
- Bonus actions
- Sources of Psychic damage
- Bugs
- Item summoning actions
uids:
- Shout_ShadowBlade_Class
properties:
  Cost: Bonus Action + Level 2 Spell Slot
  'Damage: 2~16 + modifiers': 2d8 + Strength or Dexterity modifier Psychic
  Details: 'Range: Self'
---

# Shadow Blade

> For the weapon created by this spell, see [Shadow Blade (weapon)](https://bg3.wiki/wiki/Shadow_Blade_(weapon)). For the passive feature, see [Shadow Blade (passive feature)](https://bg3.wiki/wiki/Shadow_Blade_(passive_feature)).

**Shadow Blade** is a [level 2 illusion spell](https://bg3.wiki/wiki/Spells). It creates a [Shadow Blade](https://bg3.wiki/wiki/Shadow_Blade_(weapon)) in the caster's main hand which deals [Psychic](https://bg3.wiki/wiki/Psychic) damage.

## Description

Weave a shadowy shortsword in your hand that deals 2d8 [Psychic](https://bg3.wiki/wiki/Psychic) damage.

When you use the sword to attack a target that is in [dim light](https://bg3.wiki/wiki/Lightly_Obscured) or [darkness](https://bg3.wiki/wiki/Heavily_Obscured), you make the [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) with [Advantage](https://bg3.wiki/wiki/Advantage).

The shadow blade can be unequipped and equipped again, but must remain on the spellcaster's person.*[See: Bugs]*

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 2~16 + modifiers**: 2d8 + [Strength or Dexterity modifier](https://bg3.wiki/wiki/Finesse) [Psychic](https://bg3.wiki/wiki/Psychic)
- **Details**: Range: Self

## At higher levels

- [Upcasting](https://bg3.wiki/wiki/Upcasting): When you cast this spell using a 3rd or 4th-level spell slot, the damage increases to 3d8 [Psychic](https://bg3.wiki/wiki/Psychic).
- [Upcasting](https://bg3.wiki/wiki/Upcasting): When you cast this spell using a 5th or 6th-level spell slot, the damage increases to 4d8 [Psychic](https://bg3.wiki/wiki/Psychic).

## Technical details

UID

`Shout_ShadowBlade_Class`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Item: Shadow Blade (weapon)

**[Shadow Blade](https://bg3.wiki/wiki/Shadow_Blade_(weapon))** – Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

Damage: 2~162d8 [Psychic](https://bg3.wiki/wiki/Psychic)

**Properties**

- [Shortswords](https://bg3.wiki/wiki/Shortswords)
- [Melee](https://bg3.wiki/wiki/List_of_melee_weapons)
- [Simple](https://bg3.wiki/wiki/Simple_weapons)
- [One-handed](https://bg3.wiki/wiki/Weapons#Weapon_slots)

- Price: 65 gp
- Weight: 0.9 kg (1.8 lb)

**Special properties**

-
  - **[Shadow Blade](https://bg3.wiki/wiki/Shadow_Blade_(passive_feature))**: You have [Advantage](https://bg3.wiki/wiki/Advantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) against Lightly or Heavily Obscured targets when using this blade.

## How to learn

Classes:

- Class level 3: [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Warlock](https://bg3.wiki/wiki/Warlock), and [Wizard](https://bg3.wiki/wiki/Wizard)
- Class level 7: [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster) (via spell replacement)
- Class level 8: [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight)

Granted by items:

- [Shadow Blade Ring](https://bg3.wiki/wiki/Shadow_Blade_Ring) (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest))

Other ways to learn:

- There are no scrolls available for [wizards](https://bg3.wiki/wiki/Wizard) to [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) to their spellbooks.

## Notes

- The caster has innate proficiency with the summoned weapon, so wizards and sorcerers who lack [shortsword](https://bg3.wiki/wiki/Shortswords) proficiency can still wield it properly.
- A Shadow Blade item produced by this spell remains in the caster's inventory until long rest or until the caster is knocked unconscious, even if unprepared. As such, it can be cast at the beginning of the day and then swapped for a more useful spell later. However, the Shadow Blade's damage reduces to 2d8 [Psychic](https://bg3.wiki/wiki/Psychic) upon doing so, treating any upcast version as if cast at 2nd level.

## Bugs

- The spell is not properly included in Arcane Trickster's [illusion and enchantment spell list](https://bg3.wiki/wiki/List_of_Arcane_Trickster_spells), but can still be learned at level 7 via spell replacement.
- Having any [hireling](https://bg3.wiki/wiki/Hireling) cast the spell, then adding any item to their inventory, immediately recalling their soul, and then hiring them again, creates a permanent [Shadow Blade](https://bg3.wiki/wiki/Shadow_Blade_(weapon)) in their inventory, which anyone can use. It is then possible to do this again to have two permanent Shadow Blades and dual wield them. If obtained in this manner, the permanent Shadow Blade only uses the spell's base damage, even if it was originally created via upcasting, and requires [proficiency](https://bg3.wiki/wiki/Proficiency#Weapon_proficiency) to wield properly. These permanent Shadow Blades do not properly function with various effects, such as [Battlemage's Power](https://bg3.wiki/wiki/Battlemage%27s_Power).
