---
id: ritual-axe
title_en: Ritual Axe
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Ritual_Axe
source_revision: 422414
source_lastmod: '2026-11-25T16:26:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Simple weapons
- Handaxes
- Uncommon items
- Sources of Piercing damage
- Sources of Slashing damage
- Low HP set
uids:
- WPN_GOB_PainPriest_Handaxe
- 5c996c03-99e9-40c1-8acf-d761550d26f5
- GOB_PainPriest_Handaxe
properties:
  Damage: 1d6 (1~6) + Strength modifier Slashing
  Details:
  - Handaxes
  - 'Rarity: Uncommon'
  - 'Enchantment: None'
  - One-Handed
  - Light
  - Thrown
  - Dippable
  - Consumable by Gale
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 0.9 kg (1.8 lb)'
  - 'Price: 280 gp'
  - UID WPN_GOB_PainPriest_Handaxe UUID 5c996c03-99e9-40c1-8acf-d761550d26f5 Stats GOB_PainPriest_Handaxe
---

# Ritual Axe

Ritual Axe is an uncommon [Handaxe](handaxe.md) which inflicts [Bane](../../conditions/bane-condition.md) against the wielder's targets.

Though shiny and recently polished, dried blood still fills the deepest crevices of this axe.

## Properties

- **Damage**: 1d6 (1~6) + [Strength modifier](../../core-rules/damage.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - [Handaxes](../other/handaxes.md)
  - Rarity: Uncommon
  - Enchantment: None
  - One-Handed
  - [Light](../weapon-properties/light-weapon-property.md)
  - [Thrown](../weapon-properties/thrown.md)
  - [Dippable](../../features/actions/dip.md)
  - [Consumable](https://bg3.wiki/wiki/List_of_Items_consumable_by_Gale) by [Gale](https://bg3.wiki/wiki/Gale)
  - Melee: 1.5 m (5 ft)
  - Weight: 0.9 kg (1.8 lb)
  - Price: 280 gp
  - UID `WPN_GOB_PainPriest_Handaxe` UUID `5c996c03-99e9-40c1-8acf-d761550d26f5` Stats `GOB_PainPriest_Handaxe`

### Special

**The holder of this item gains:**

- **[The Scourge Mistress' Bane](../../features/passive/the-scourge-mistress-bane.md)**: Chance to inflict upon the target a 1d4 penalty to [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md). If the attacker still has 50% or more [hit points](../../core-rules/hit-points.md), they take 1d6 [Piercing](../../core-rules/damage-types/piercing.md) themselves.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Lacerate](../../features/actions/lacerate.md) (Action)**: Slash at your target's vital points to make it [Bleed](../../conditions/bleeding.md). (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Shattered Sanctum](../../locations/shattered-sanctum.md) X: 338 Y: -26: on the table next to [Abdirak](../../creatures/abdirak.md)

## Notes

*Notes included from [The Scourge Mistress' Bane](../../features/passive/the-scourge-mistress-bane.md):*

- The [Bane](../../conditions/bane-condition.md) condition applied by this weapon is the same as the [Bane](../../spells/level-1/bane-spell.md) spell and does not stack.
- Because of the bug listed below, the Battle Master Fighter's [Sweeping Attack](https://bg3.wiki/wiki/Sweeping_Attack) applies this debuff to every target within the cone's area of effect, hit or miss.
- Many situations increase the self-damage dealt by this passive feature:
  - The [Savage Attacker](../../features/passive/savage-attacker.md) feat results in secondary damage being re-rolled higher.
  - A critical hit with this axe doubles the self-damage.
  - Some damage riders such as [Lightning Charges](../../conditions/lightning-charges.md), radiant damage from the [Callous Glow Ring](../rings/callous-glow-ring.md) and [Psionic Overload](../../features/illithid-powers/psionic-overload.md) increase the self-damage.
- Effects which reduce incoming piercing damage reduce the self-inflicted damage.
  - However, as the self-damage is classified as magical, [Heavy Armour Master](../../features/passive/heavy-armour-master.md) damage reduction does not apply.
- If at 50% health or higher, the wielder suffers self-damage even if the target dies from the axe blow.

## Bugs

*Bugs included from [The Scourge Mistress' Bane](../../features/passive/the-scourge-mistress-bane.md):*

- While the item description says 'chance,' [Bane](../../spells/level-1/bane-spell.md) is always inflicted on a hit.
- If the wielder of this axe is at 50% health or higher and they use [Non-Lethal Damage](https://bg3.wiki/wiki/Non-Lethal_Damage_(condition)) to knock out an enemy with it, they will also be knocked out, even if at full HP.
