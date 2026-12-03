---
id: gloves-of-soul-catching
title_en: Gloves of Soul Catching
section: equipment/handwear
source_url: https://bg3.wiki/wiki/Gloves_of_Soul_Catching
source_revision: 418975
source_lastmod: '2026-11-24T04:00:57Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Equipment pages with galleries
- Bugs
- Gloves
- Legendary items
- Constitution set
- Modify Ability Score set
- Sources of Force damage
- Force set
- Self-Heal set
- Soul set
uids:
- MAG_PHB_OfSoulCatching_Gloves
- c1342b19-c898-451c-b2e8-6eb6666fe1c2
- MAG_PHB_OfSoulCatching_Gloves
- ARM_Cloth_Magic_A_Gloves
---

# Gloves of Soul Catching

The Gloves of Soul Catching are a legendary pair of [Gloves](../other/handwear.md). They grant additional Force damage to unarmed attacks, +2 [Constitution](../../core-rules/abilities/constitution.md), and heal the wearer after an unarmed attack.

Formerly worn by Autumnal Baskin, a professional meditator turned bare-knuckle champion, who gained enlightenment via two methods. The second was getting a lot of fighting acumen. Advanced cosmic harmony is a nose. Sometimes you've got to break it a few times to get the best of things.

## Properties

- [Gloves](../other/handwear.md)
- Rarity: Legendary
- Weight: 0.5 kg (1 lb)
- Price: 960 gp
- UID `MAG_PHB_OfSoulCatching_Gloves` UUID `c1342b19-c898-451c-b2e8-6eb6666fe1c2` Stats `MAG_PHB_OfSoulCatching_Gloves` File `ARM_Cloth_Magic_A_Gloves`

### Special

The wearer of this item gains:

- [Constitution](../../core-rules/abilities/constitution.md) +2, up to 20

- **[Soul Fist](../../features/passive/soul-fist.md)**: Your unarmed attacks deal an additional 1d10 [Force](../../core-rules/damage-types/force.md) damage.

- **[Soul Catching](../../features/passive/soul-catching.md)**: Once per turn, on an unarmed hit, you regain 10 [Hit Points](../../core-rules/hit-points.md). Alternatively, you may forego healing to gain a +5 bonus on an [Attack Roll](../../core-rules/attacks.md) or [Saving Throw](../../core-rules/saving-throws.md) until the end of your next turn.*[[See: Bugs](../../features/passive/soul-catching.md)]*

## Where to find

- [House of Hope](../../locations/house-of-hope.md) X: -6477 Y: 2884: Given by [Hope](../../creatures/hope.md) for completing her quest [Save Hope](../../quests/save-hope.md)

## Bugs

*Bugs included from [Soul Catching](../../features/passive/soul-catching.md):*

- Soul Catching has numerous errors:
  - It states it requires an 'unarmed hit' while the [Grasp Essence](https://bg3.wiki/wiki/Grasp_Essence_(condition)) condition states "hit a creature with an unarmed attack". Functionally, any damaging unarmed attack will trigger the effect, even against world items.
  - It states the wielder regains 10 [Hit Points](../../core-rules/hit-points.md), but instead it grants an a free action that, when used, provides the healing.
  - It states the wielder may gain Advantage on attack rolls *and* saving throws until the end of their next turn, while the Grasp Essence condition states the wielder may gain Advantage on attack rolls *or* saving throws before the end of their next turn.
  - Advantage is not actually gained, but rather a free reaction is granted that provides the wielder with a choice of either adding a +5 bonus to a single attack roll or to a single saving throw, at which time the Grasp Essence condition is removed.
  - Due to a coding error, Grasp Essence is removed from the wielder if they take damage and do not have any temporary HP.
