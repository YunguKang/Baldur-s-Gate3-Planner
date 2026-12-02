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

Thisobald's Brewed-Up Bellyglummer is a [Consumable](https://bg3.wiki/wiki/Consumables) ([Coating](https://bg3.wiki/wiki/Coatings)). It can be applied to a weapon to give it special properties for ten turns.

A truly despicable poison devised from an agglutination of corpse roses by the experimental mind of [Thisobald Thorm](https://bg3.wiki/wiki/Thisobald_Thorm).

## Properties

- [Coatings](https://bg3.wiki/wiki/Coatings)
- Single Use
- Rarity: Very rare
- Weight: 0.2 kg (0.4 lb)
- Price: 65 gp
- UID `UNI_Poison_Brewer` UUID `6db9ed3d-2d72-43ad-a2b8-02365728f29f` Stats `UNI_Poison_Brewer`

### Effect

[Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)

- Coat your active weapon with Thisobald's Brewed-up Bellyglummer.

## Condition: Coated in Brewed-Up Bellyglummer

**[Coated in Brewed-Up Bellyglummer](https://bg3.wiki/wiki/Coated_in_Brewed-Up_Bellyglummer)**

Duration: 10 turns

- Weapon is coated in Brewed-Up Bellyglummer. Targets must succeed a [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 17 [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or become [Poisoned](https://bg3.wiki/wiki/Brewed-Up_Bellyglummer).

## Condition: Brewed-up Bellyglummer

**[Brewed-Up Bellyglummer](https://bg3.wiki/wiki/Brewed-Up_Bellyglummer)**

Duration: Until successful [saving throw](https://bg3.wiki/wiki/Saving_throw)

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 17)

- Suffers [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and [Ability Checks](https://bg3.wiki/wiki/Checks)
- Affected entity takes 1d6 [Poison](https://bg3.wiki/wiki/Poison) damage at the end of its next turn.

## Where to find

- Crafted via [Alchemy](https://bg3.wiki/wiki/Alchemy) by combining [Salts of Corpse Rose](https://bg3.wiki/wiki/Salts_of_Corpse_Rose) (procured from [Corpse Rose](https://bg3.wiki/wiki/Corpse_Rose)) and any [Suspension](https://bg3.wiki/wiki/Alchemy#Extractions)

## Notes

- This item *cannot* be [thrown](https://bg3.wiki/wiki/Throw) as a [Grenade](https://bg3.wiki/wiki/Grenades) to inflict its effects in an area.

- Unlike toxins, this poison's damage can only be applied once per turn.
- Crafting this for the first time grants the following [inspirational events](https://bg3.wiki/wiki/Inspiration):
  - [Notes of an Amateur](https://bg3.wiki/wiki/Criminal#Notes_of_an_Amateur) for characters with the [Criminal](https://bg3.wiki/wiki/Criminal) background
  - [Special Iced Arsenic... Brew?](https://bg3.wiki/wiki/Guild_Artisan#Special_Iced_Arsenic..._Brew?) for characters with the [Guild Artisan](https://bg3.wiki/wiki/Guild_Artisan) background

## Bugs

- Unlike other poisons, this does not give the **Inoculated** condition on a successful save, so it is possible to try to apply this poison to the same target multiple times in the same turn. This is due to a coding error where a non-existent condition `UNI_POISON_IMMUNE` is attempted to be applied instead of the correct condition `UNI_POISON_BREWER_IMMUNE`, which would provide **Inoculated: Bellyglummer**.
- The hidden technical condition which is responsible for applying the poison condition to struck targets triggers the passives from [Boots of Stormy Clamour](https://bg3.wiki/wiki/Boots_of_Stormy_Clamour), [Coldbrim Hat](https://bg3.wiki/wiki/Coldbrim_Hat), and [Diadem of Arcane Synergy](https://bg3.wiki/wiki/Diadem_of_Arcane_Synergy), even when the target succeeds a saving throw and the poison condition is not applied.
