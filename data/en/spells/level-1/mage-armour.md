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

**Mage Armour** is a [level 1 abjuration spell](../spells.md). It allows spellcasters to surround an unarmoured creature (including themselves, if unarmoured) with magical protection.

## Description

Surround an unarmoured creature in a protective magical force. Its [Armour Class](../../core-rules/armour-class.md) increases to 13 + its [Dexterity modifier](../../core-rules/abilities/dexterity.md).

This effect does not stack with [Unarmoured Defence](https://bg3.wiki/wiki/Unarmoured_Defence).

The target can't be wearing [Armour](../../equipment/armour/armour.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Details**: Melee: 1.5 m (5 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_MageArmor`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Mage Armour

**[Mage Armour](../../conditions/mage-armour-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Base [Armour Class](../../core-rules/armour-class.md) is 13.

## How to learn

Classes:

- Class level 1: [Sorcerer](../../classes/sorcerer.md) and [Wizard](../../classes/wizard.md)
- Class level 3: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) and [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Granted by features:

- [Magic Initiate: Sorcerer](../../features/passive/magic-initiate-sorcerer.md)
- [Magic Initiate: Wizard](../../features/passive/magic-initiate-wizard.md)

Granted by items:

- [Moon Devotion Robe](../../equipment/armour/moon-devotion-robe.md)

Other ways to learn:

- Also granted to [Warlocks](../../classes/warlock.md) who choose the [Eldritch Invocation](../../features/other/eldritch-invocation.md) [Armour of Shadows](../../features/passive/armour-of-shadows.md) at level 2+. This version of the spell only targets the caster, and does not expend a [Spell Slot](../spells.md).
- [Wizards](../../classes/wizard.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Mage Armour](https://bg3.wiki/wiki/Scroll_of_Mage_Armour) to their spellbooks.

## Notes

- This buff persists if the caster is removed from the active party, even if rejoining later.
  - If cast by a [wizard](../../classes/wizard.md), this spell must remain [prepared](../spells.md) by the party member who cast it; removing Mage Armour from the caster's Prepared Spells list immediately removes the buff from all party members whom the caster applied it to. If applied by using a [scroll](https://bg3.wiki/wiki/Scroll_of_Mage_Armour) directly, instead of [transcribing](../../core-rules/transcribing-scrolls.md) it into a wizard's spellbook, then the caster need not keep the spell prepared to maintain the buff.
- If a party member who has Mage Armour equips a piece of Armour, the buff is removed. Mage Armour is not reapplied when unequipping that Armour; it must be cast on them once more.
- The normal base [Armour Class](../../core-rules/armour-class.md) is 10 + [Dexterity modifier](../../core-rules/abilities/dexterity.md); this spell changes it to 13 + Dexterity modifier.
  - The recipient still get bonuses from other sources that do not change their base armour class, such as +1 AC [robes](../../equipment/armour/clothing.md), [Bracers of Defence](../../equipment/handwear/bracers-of-defence.md), [Shield of Faith](../../conditions/shield-of-faith-condition.md), etc.
- [Gloves](../../equipment/other/handwear.md) and [Helmets](../../equipment/other/headwear.md) marked as [Light](../../equipment/armour/armour.md), [Medium](../../equipment/armour/armour.md) or [Heavy Armour](../../equipment/armour/armour.md) count as armour, and prevent Mage Armour from working.
- Mage Armour works while a [Shield](../../equipment/other/shields-equipment.md) is equipped.
- [Mage Armour](../../conditions/mage-armour-condition.md), [Draconic Resilience](../../features/passive/draconic-resilience.md), [Unarmoured Defence (Barbarian)](../../features/passive/unarmoured-defence-barbarian.md), [Unarmoured Defence (Monk)](../../features/passive/unarmoured-defence-monk.md) and [Barkskin](../../conditions/barkskin-condition.md) all change base armour class and therefore do not stack.
  - If the recipient has multiples of these they only get the benefit which provides the best [Armour Class](../../core-rules/armour-class.md).
- Mage Armour works in [Wild Shape](../../features/actions/wild-shape.md) as long as the user has no armour equipped before transforming.
  - This effect only works on forms with a base [Armour Class](../../core-rules/armour-class.md) of less than 13.
- Mage Armour does not count as wearing armour for things like [Unarmoured Movement](../../features/passive/unarmoured-movement.md), [Become the Bulwark](../../features/passive/become-the-bulwark.md) and [Defence](../../features/passive/defence.md).
- The incantation for Mage Armour is **Mactē Virtutē**, Latin for *"With great virtue"*.
