---
id: thisobalds-brewed-up-bellyglummer
title_en: Thisobald's Brewed-Up Bellyglummer
section: items/consumables
source_url: https://bg3.wiki/wiki/Thisobald's_Brewed-Up_Bellyglummer
source_revision: 446372
source_lastmod: '2026-11-24T20:58:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Coatings
- Very rare items
- Sources of Poison damage
uids:
- UNI_Poison_Brewer
- 6db9ed3d-2d72-43ad-a2b8-02365728f29f
- UNI_Poison_Brewer
---

# Thisobald's Brewed-Up Bellyglummer

Thisobald's Brewed-Up Bellyglummer is a [Consumable](consumables.md) ([Coating](coatings.md)). It can be applied to a weapon to give it special properties for ten turns.

A truly despicable poison devised from an agglutination of corpse roses by the experimental mind of [Thisobald Thorm](../../creatures/thisobald-thorm.md).

## Properties

- [Coatings](coatings.md)
- Single Use
- Rarity: Very rare
- Weight: 0.2 kg (0.4 lb)
- Price: 65 gp
- UID `UNI_Poison_Brewer` UUID `6db9ed3d-2d72-43ad-a2b8-02365728f29f` Stats `UNI_Poison_Brewer`

### Effect

[Bonus Action](../../core-rules/resources.md)

- Coat your active weapon with Thisobald's Brewed-up Bellyglummer.

## Condition: Coated in Brewed-Up Bellyglummer

**[Coated in Brewed-Up Bellyglummer](https://bg3.wiki/wiki/Coated_in_Brewed-Up_Bellyglummer)**

Duration: 10 turns

- Weapon is coated in Brewed-Up Bellyglummer. Targets must succeed a [DC](../../core-rules/dice-rolls.md) 17 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) or become [Poisoned](https://bg3.wiki/wiki/Brewed-Up_Bellyglummer).

## Condition: Brewed-up Bellyglummer

**[Brewed-Up Bellyglummer](https://bg3.wiki/wiki/Brewed-Up_Bellyglummer)**

Duration: Until successful [saving throw](../../core-rules/saving-throws.md)

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 17)

- Suffers [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md)
- Affected entity takes 1d6 [Poison](../../core-rules/damage-types/poison.md) damage at the end of its next turn.

## Where to find

- Crafted via [Alchemy](../../core-rules/alchemy.md) by combining [Salts of Corpse Rose](../other/salts-of-corpse-rose.md) (procured from [Corpse Rose](../other/corpse-rose.md)) and any [Suspension](../../core-rules/alchemy.md)

## Notes

- This item *cannot* be [thrown](../../features/actions/throw.md) as a [Grenade](grenades.md) to inflict its effects in an area.

- Unlike toxins, this poison's damage can only be applied once per turn.
- Crafting this for the first time grants the following [inspirational events](../../core-rules/inspiration.md):
  - [Notes of an Amateur](../../backgrounds/criminal.md) for characters with the [Criminal](../../backgrounds/criminal.md) background
  - [Special Iced Arsenic... Brew?](../../backgrounds/guild-artisan.md) for characters with the [Guild Artisan](../../backgrounds/guild-artisan.md) background

## Bugs

- Unlike other poisons, this does not give the **Inoculated** condition on a successful save, so it is possible to try to apply this poison to the same target multiple times in the same turn. This is due to a coding error where a non-existent condition `UNI_POISON_IMMUNE` is attempted to be applied instead of the correct condition `UNI_POISON_BREWER_IMMUNE`, which would provide **Inoculated: Bellyglummer**.
- The hidden technical condition which is responsible for applying the poison condition to struck targets triggers the passives from [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md), [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md), and [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md), even when the target succeeds a saving throw and the poison condition is not applied.
