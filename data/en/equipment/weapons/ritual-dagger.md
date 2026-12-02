---
id: ritual-dagger
title_en: Ritual Dagger
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Ritual_Dagger
source_revision: 422415
source_lastmod: '2026-11-25T16:26:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Simple weapons
- Daggers
- Uncommon items
- Sources of Piercing damage
- Sources of Slashing damage
- Low HP set
uids:
- WPN_GOB_PainPriest_Dagger
- 11aa209f-6e42-40bd-a12c-aa33445c21ea
- GOB_PainPriest_Dagger
properties:
  Damage: 1d4 (1~4) + Strength or Dexterity modifier Piercing
  Details:
  - Daggers
  - 'Rarity: Uncommon'
  - 'Enchantment: None'
  - One-Handed
  - Finesse
  - Light
  - Thrown
  - Dippable
  - Consumable by Gale
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 0.45 kg (0.9 lb)'
  - 'Price: 320 gp'
  - UID WPN_GOB_PainPriest_Dagger UUID 11aa209f-6e42-40bd-a12c-aa33445c21ea Stats GOB_PainPriest_Dagger
---

# Ritual Dagger

> Not to be confused with [Ritual Dagger of Shar](ritual-dagger-of-shar.md)

Ritual Dagger is an uncommon [dagger](../other/daggers.md) that temporarily [Blesses](../../spells/level-1/bless.md) the wielder when dealing damage to an enemy - or to themselves.

The leader handle is smooth with use, and slick with fresh blood.

## Properties

- **Damage**: 1d4 (1~4) + [Strength or Dexterity modifier](../../core-rules/damage.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Daggers](../other/daggers.md)
  - Rarity: Uncommon
  - Enchantment: None
  - One-Handed
  - [Finesse](../weapon-properties/finesse.md)
  - [Light](../weapon-properties/light-weapon-property.md)
  - [Thrown](../weapon-properties/thrown.md)
  - [Dippable](../../features/actions/dip.md)
  - [Consumable](https://bg3.wiki/wiki/List_of_Items_consumable_by_Gale) by [Gale](https://bg3.wiki/wiki/Gale)
  - Melee: 1.5 m (5 ft)
  - Weight: 0.45 kg (0.9 lb)
  - Price: 320 gp
  - UID `WPN_GOB_PainPriest_Dagger` UUID `11aa209f-6e42-40bd-a12c-aa33445c21ea` Stats `GOB_PainPriest_Dagger`

### Special

**The holder of this item gains:**

- **[Blood Sacrifice](../../features/actions/blood-sacrifice.md) (Bonus Action)**: Pain is a path to power. Take 1d4 [Slashing](../../core-rules/damage-types/slashing.md) damage to receive +1d4 bonus to [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md).

- **[The Pain Maiden's Blessing](../../features/passive/the-pain-maidens-blessing.md)**: After a successful attack with this dagger, the wielder receives a +1d4 bonus to [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md) until the end of their next turn.*[[See: Bugs](../../features/passive/the-pain-maidens-blessing.md)]*

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Piercing Strike](../../features/actions/piercing-strike.md) (Action)**: Stab an enemy and possibly inflict [Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Shattered Sanctum](../../locations/shattered-sanctum.md) X: 338 Y: -26: Near [Abdirak](../../creatures/abdirak.md) or carried by him

## Notes

- Depending on when the party members arrive, Abdirak may be carrying it, or it may be on the table or the floor near him.
- Both effects of this weapon grant the condition [The Pain Maiden's Blessing](https://bg3.wiki/wiki/The_Pain_Maiden's_Blessing_(condition)), which is equivalent to a 1-turn duration [Bless](../../conditions/bless-condition.md) for the wielder. It does not stack with other conditions with the same [stack ID](../../core-rules/conditions.md) as Bless or with itself.
- In comparison to the [Ritual Axe](ritual-axe.md), the self-damage caused by Blood Sacrifice is not magical, so it can be reduced even by non-magical damage reduction effects like [Heavy Armour Master](../../features/passive/heavy-armour-master.md).

## Bugs

*Bugs included from [The Pain Maiden's Blessing](../../features/passive/the-pain-maidens-blessing.md):*

- When dual-wielding the Ritual Dagger with a [flail](../other/flails.md) or [morningstar](../other/morningstars.md) using the [Dual Wielder](../../features/passive/dual-wielder.md) feat, [Tenacity](../../features/passive/tenacity.md) can be triggered by missing an attack with the dagger, dealing [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage and triggering The Pain Maiden's Blessing.
- The description of The Pain Maiden's Blessing erroneously claims that the effect lasts until the *end* of the next turn, but it is instead removed at the *start* of it.
