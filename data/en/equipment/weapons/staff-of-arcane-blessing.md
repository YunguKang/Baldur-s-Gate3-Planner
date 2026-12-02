---
id: staff-of-arcane-blessing
title_en: Staff of Arcane Blessing
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Staff_of_Arcane_Blessing
source_revision: 423533
source_lastmod: '2026-11-25T16:26:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Simple weapons
- Quarterstaves
- Uncommon items
- Sources of Bludgeoning damage
uids:
- UNI_UND_Tower_StaffBlessMystra
- da0ba39a-366d-456b-8dbd-1c5790ca40bf
- UND_Tower_StaffBlessMystra
properties:
  One-handed damage: 1d6 (1~6) + Strength modifier Bludgeoning
  Two-handed damage: 1d8 (1~8) + Strength modifier Bludgeoning
  Details:
  - Quarterstaves
  - 'Rarity: Uncommon'
  - 'Enchantment: None'
  - Versatile
  - Dippable
  - Consumable by Gale
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 1.8 kg (3.6 lb)'
  - 'Price: 100 gp'
  - UID UNI_UND_Tower_StaffBlessMystra UUID da0ba39a-366d-456b-8dbd-1c5790ca40bf Stats UND_Tower_StaffBlessMystra
---

# Staff of Arcane Blessing

Staff of Arcane Blessing is an uncommon [Quarterstaff](../other/quarterstaves.md) which grants the wielder the ability to cast [Bless](../../spells/level-1/bless.md). In addition, all [Bless](../../spells/level-1/bless.md) spells cast by the wielder grant an additional +1d4 to spell attack rolls.

Though dust has settled into every nook and cranny of this staff, it still emanates a soothing aura. Its [previous owner](https://bg3.wiki/wiki/Lenore_De_Hurst) cast it aside - forgotten because there was nobody to bless.

## Properties

- **One-handed damage**: 1d6 (1~6) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Two-handed damage**: 1d8 (1~8) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [Quarterstaves](../other/quarterstaves.md)
  - Rarity: Uncommon
  - Enchantment: None
  - [Versatile](../weapon-properties/versatile.md)
  - [Dippable](../../features/actions/dip.md)
  - [Consumable](https://bg3.wiki/wiki/List_of_Items_consumable_by_Gale) by [Gale](https://bg3.wiki/wiki/Gale)
  - Melee: 1.5 m (5 ft)
  - Weight: 1.8 kg (3.6 lb)
  - Price: 100 gp
  - UID `UNI_UND_Tower_StaffBlessMystra` UUID `da0ba39a-366d-456b-8dbd-1c5790ca40bf` Stats `UND_Tower_StaffBlessMystra`

### Special

**The holder of this item gains:**

- **[Bless](../../spells/level-1/bless.md) (Action)**: Cast as a level 1 spell (Recharge: [Long rest](../../core-rules/resting.md).)

- **[Mystra's Blessing](../../features/passive/mystras-blessing.md)**: Creatures you [Bless](../../spells/level-1/bless.md) also gain [Mystra's Blessing](../../conditions/mystras-blessing-staff-of-arcane-blessing.md) for an additional 1d4 bonus to spell attack rolls.*[[See: Bugs](../../features/passive/mystras-blessing.md)]*

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Topple](../../features/actions/topple.md) (Action)**: Swipe at a creature to knock it [Prone](../../conditions/prone.md). (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Arcane Tower](https://bg3.wiki/wiki/Arcane_Tower) X: 164 Y: 432: Leaning against a table in the basement

## Notes

- To reach the basement, the player must either convince [Bernard](https://bg3.wiki/wiki/Bernard) on the top floor to leave [Guiding Light](../rings/guiding-light.md) on a table, or defeat Bernard and take it. The ring can be used to activate a secret button on the tower's teleporter pad to reach the basement.
- Another way to reach the basement of the [Arcane Tower](https://bg3.wiki/wiki/Arcane_Tower) is to go up the stairs behind the generator, use [Feather Fall](../../spells/level-1/feather-fall.md), and jump down to the gap between the wall and the wooden staircase.
- If the party has a character capable of casting [Mage Hand](../../spells/level-0/mage-hand.md), they can also cast it under the stairs through the same gap, and direct it to operate the switch which will open a hidden door in the wall.

## Bugs

*Bugs included from [Mystra's Blessing](../../features/passive/mystras-blessing.md):*

- The in-game description of this passive feature is not entirely correct, and reads as follows:

> *Bless grants an additional 1d4 to Saving Throws and Weapon Attack Rolls, and an additional 2d4 to Spell Attack Rolls.*

- Instead, creatures Blessed with the Staff of Arcane Blessing gain two separate conditions:
  - The regular [Bless condition](../../conditions/bless-condition.md), which grants a 1d4 bonus to all saving throws and attack rolls.
  - The special [Mystra's Blessing condition](../../conditions/mystras-blessing-staff-of-arcane-blessing.md), which grants another 1d4 bonus, but only to spell attack rolls.

- Specifically, it is possible to lose the regular Bless condition (due to the caster losing [concentration](../../core-rules/concentration.md)) while retaining the Mystra's Blessing condition. In this case, the creature is left with a 1d4 bonus to spell attack rolls, but loses the other 1d4 bonuses, despite the tooltip of the condition claiming otherwise.

- Mystra's Blessing is only applied when Bless is cast using a level 1 or level 2 spell slot, in addition to the once-per-day version granted by the staff itself.
