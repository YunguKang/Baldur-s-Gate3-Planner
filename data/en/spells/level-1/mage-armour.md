---
id: mage-armour
title_en: Mage Armour
section: spells/level-1
source_url: https://bg3.wiki/wiki/Mage_Armour
source_revision: 444785
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 1 Spells
- Abjuration spells
- Spells that can be transcribed
- Actions
uids:
- Target_MageArmor
properties:
  Cost: Action + Level 1 Spell Slot
  Details: 'Melee: 1.5 m (5 ft)'
---

# Mage Armour

**Mage Armour** is a [level 1 abjuration spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to surround an unarmoured creature (including themselves, if unarmoured) with magical protection.

## Description

Surround an unarmoured creature in a protective magical force. Its [Armour Class](https://bg3.wiki/wiki/Armour_Class) increases to 13 + its [Dexterity modifier](https://bg3.wiki/wiki/Dexterity#Dexterity_modifier_chart).

This effect does not stack with [Unarmoured Defence](https://bg3.wiki/wiki/Unarmoured_Defence).

The target can't be wearing [Armour](https://bg3.wiki/wiki/Armour).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**: Melee: 1.5 m (5 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_MageArmor`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Mage Armour

**[Mage Armour](https://bg3.wiki/wiki/Mage_Armour_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- Base [Armour Class](https://bg3.wiki/wiki/Armour_Class) is 13.

## How to learn

Classes:

- Class level 1: [Sorcerer](https://bg3.wiki/wiki/Sorcerer) and [Wizard](https://bg3.wiki/wiki/Wizard)
- Class level 3: [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster) and [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight)

Granted by features:

- [Magic Initiate: Sorcerer](https://bg3.wiki/wiki/Magic_Initiate:_Sorcerer)
- [Magic Initiate: Wizard](https://bg3.wiki/wiki/Magic_Initiate:_Wizard)

Granted by items:

- [Moon Devotion Robe](https://bg3.wiki/wiki/Moon_Devotion_Robe)

Other ways to learn:

- Also granted to [Warlocks](https://bg3.wiki/wiki/Warlock) who choose the [Eldritch Invocation](https://bg3.wiki/wiki/Eldritch_Invocation) [Armour of Shadows](https://bg3.wiki/wiki/Armour_of_Shadows) at level 2+. This version of the spell only targets the caster, and does not expend a [Spell Slot](https://bg3.wiki/wiki/Spells#Spell_Slots).
- [Wizards](https://bg3.wiki/wiki/Wizard) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Mage Armour](https://bg3.wiki/wiki/Scroll_of_Mage_Armour) to their spellbooks.

## Notes

- This buff persists if the caster is removed from the active party, even if rejoining later.
  - If cast by a [wizard](https://bg3.wiki/wiki/Wizard), this spell must remain [prepared](https://bg3.wiki/wiki/Prepared_spells) by the party member who cast it; removing Mage Armour from the caster's Prepared Spells list immediately removes the buff from all party members whom the caster applied it to. If applied by using a [scroll](https://bg3.wiki/wiki/Scroll_of_Mage_Armour) directly, instead of [transcribing](https://bg3.wiki/wiki/Transcribing_scrolls) it into a wizard's spellbook, then the caster need not keep the spell prepared to maintain the buff.
- If a party member who has Mage Armour equips a piece of Armour, the buff is removed. Mage Armour is not reapplied when unequipping that Armour; it must be cast on them once more.
- The normal base [Armour Class](https://bg3.wiki/wiki/Armour_Class) is 10 + [Dexterity modifier](https://bg3.wiki/wiki/Dexterity); this spell changes it to 13 + Dexterity modifier.
  - The recipient still get bonuses from other sources that do not change their base armour class, such as +1 AC [robes](https://bg3.wiki/wiki/Robes), [Bracers of Defence](https://bg3.wiki/wiki/Bracers_of_Defence), [Shield of Faith](https://bg3.wiki/wiki/Shield_of_Faith_(condition)), etc.
- [Gloves](https://bg3.wiki/wiki/Gloves) and [Helmets](https://bg3.wiki/wiki/Helmets) marked as [Light](https://bg3.wiki/wiki/Light_Armour), [Medium](https://bg3.wiki/wiki/Medium_Armour) or [Heavy Armour](https://bg3.wiki/wiki/Heavy_Armour) count as armour, and prevent Mage Armour from working.
- Mage Armour works while a [Shield](https://bg3.wiki/wiki/Shields) is equipped.
- [Mage Armour](https://bg3.wiki/wiki/Mage_Armour_(condition)), [Draconic Resilience](https://bg3.wiki/wiki/Draconic_Resilience), [Unarmoured Defence (Barbarian)](https://bg3.wiki/wiki/Unarmoured_Defence_(Barbarian)), [Unarmoured Defence (Monk)](https://bg3.wiki/wiki/Unarmoured_Defence_(Monk)) and [Barkskin](https://bg3.wiki/wiki/Barkskin_(condition)) all change base armour class and therefore do not stack.
  - If the recipient has multiples of these they only get the benefit which provides the best [Armour Class](https://bg3.wiki/wiki/Armour_Class).
- Mage Armour works in [Wild Shape](https://bg3.wiki/wiki/Wild_Shape) as long as the user has no armour equipped before transforming.
  - This effect only works on forms with a base [Armour Class](https://bg3.wiki/wiki/Armour_Class) of less than 13.
- Mage Armour does not count as wearing armour for things like [Unarmoured Movement](https://bg3.wiki/wiki/Unarmoured_Movement), [Become the Bulwark](https://bg3.wiki/wiki/Become_the_Bulwark) and [Defence](https://bg3.wiki/wiki/Defence).
- The incantation for Mage Armour is **Mactē Virtutē**, Latin for *"With great virtue"*.
