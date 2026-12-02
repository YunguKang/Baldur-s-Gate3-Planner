---
id: force-absorption
title_en: Force Absorption
section: features/passive
source_url: https://bg3.wiki/wiki/Force_Absorption
source_revision: 432577
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Passive features
uids:
- MAG_ZOC_ForceConduit_HeavyArmor_Passive
---

# Force Absorption

**Force Absorption** is a passive feature that increases your defenses as you get hit.

## Description

Gain **2** turns of [Force Conduit](https://bg3.wiki/wiki/Force_Conduit) when taking [Slashing](https://bg3.wiki/wiki/Slashing), [Piercing](https://bg3.wiki/wiki/Piercing), or [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) damage.

## Technical details

UID

`MAG_ZOC_ForceConduit_HeavyArmor_Passive`

Stats functor context: `OnDamaged`

## Condition: Force Conduit

**[Force Conduit](https://bg3.wiki/wiki/Force_Conduit)**

Duration: 2 turns

- [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning), [Piercing](https://bg3.wiki/wiki/Piercing), and [Slashing](https://bg3.wiki/wiki/Slashing) damage against the affected entity is reduced by 1 per turn remaining.
- If the entity takes damage while it has 5 or more turns remaining, it deals 1d4 [Force](https://bg3.wiki/wiki/Force)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage in a 6 m (20 ft) radius.
- Maximum Duration: 7 turns.

## How to learn

Granted by the equipment:

- [Rippling Force Mail](https://bg3.wiki/wiki/Rippling_Force_Mail)

## Notes

- **Force Absorption** adds 2 turns of [Force Conduit](https://bg3.wiki/wiki/Force_Conduit) when the character takes at least 1 point of [Slashing](https://bg3.wiki/wiki/Slashing), [Piercing](https://bg3.wiki/wiki/Piercing), or [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) damage, including damage from falling, [Warding Bond](https://bg3.wiki/wiki/Warding_Bond) redirected damage, or self-damage effects (such as [Blood Sacrifice](https://bg3.wiki/wiki/Blood_Sacrifice) and [The Scourge Mistress' Bane](https://bg3.wiki/wiki/The_Scourge_Mistress%27_Bane)).
- If the incoming damage is reduced to zero by a damage reduction effect, such as [Force Conduit](https://bg3.wiki/wiki/Force_Conduit) or [Heavy Armour Master](https://bg3.wiki/wiki/Heavy_Armour_Master), no turns are added.
- When [Force Conduit](https://bg3.wiki/wiki/Force_Conduit) triggers its 1d4 [Force](https://bg3.wiki/wiki/Force) area damage, it normally reduces its own stacks to zero. With **Force Absorption**, however, the character immediately regains 2 stacks, keeping some damage reduction.
