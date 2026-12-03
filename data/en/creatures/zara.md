---
id: zara
title_en: Zara
section: creatures
source_url: https://bg3.wiki/wiki/Zara
source_revision: 426137
source_lastmod: '2026-11-28T04:25:47Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Creature pages with no equipment
- Creatures Resistant to all Bludgeoning
- Creatures Resistant to all Piercing
- Creatures Resistant to all Slashing
- Creatures Immune to all Necrotic
- Creatures Immune to all Poison
- Creatures Vulnerable to Fire
- Transcripts
- Mummies
- Undead
- Characters
- Characters in Rivington
- Characters in Act Three
- Members of the Circus of the Last Days
- Traders
---

# Zara

## Zara the Mummy

- In-game
- Model
- Portrait

### Identity

Female

### Voice / Actor

- [Holly-Marie Michael](https://www.imdb.com/name/nm3997487)

### Role

[Trader](../core-rules/traders.md)

### Faction

[Circus of the Last Days](../locations/circus-of-the-last-days.md)

## Stats

### Size

[Medium](../core-rules/creature-size.md)

### Type

[Undead](../races/undead.md)

### Race

[Mummy](../races/mummy.md)

- Balanced
- Tactician

## Balanced Difficulty Stats

### Level

8

### HP

85

### AC

12

### Initiative

0

### Proficiency

+3

### Weight

50 kg (100 lb)

### Darkvision

16 m (53 ft)

### XP reward

200

| STR | DEX | CON | INT | WIS | CHA |
|---|---|---|---|---|---|
| 16<br>(+3) | 10<br>(0) | 15<br>(+2) | 6<br>(-2) | 10<br>(0) | 12<br>(+1) |

| STR | DEX | CON | INT | **WIS** | CHA |
|---|---|---|---|---|---|
| +3 | 0 | +2 | -2 | **+3** | +1 |

## Features

- [**Darkvision**](../features/passive/darkvision.md)Can see in the dark up to a certain distance.
- [**Multiattack: Frightened**](../features/passive/multiattack-frightened.md)The Mummy can [Multiattack](../features/actions/multiattack-mummy.md) if the target is [Frightened](../conditions/frightened.md).
- [**Opportunity Attack**](../features/passive/opportunity-attack.md)Attack an enemy moving out of reach.

## Tactician Difficulty Stats

### Level

8

### HP

110

### AC

12

### Initiative

0

### Proficiency

+3

### Weight

50 kg (100 lb)

### Darkvision

16 m (53 ft)

### XP reward

200

| STR | DEX | CON | INT | WIS | CHA |
|---|---|---|---|---|---|
| 16<br>(+3) | 10<br>(0) | 15<br>(+2) | 6<br>(-2) | 10<br>(0) | 12<br>(+1) |

| STR | DEX | CON | INT | **WIS** | CHA |
|---|---|---|---|---|---|
| +3 | 0 | +2 | -2 | **+3** | +1 |

## Features

- [**Darkvision**](../features/passive/darkvision.md)Can see in the dark up to a certain distance.
- [**Multiattack: Frightened**](../features/passive/multiattack-frightened.md)The Mummy can [Multiattack](../features/actions/multiattack-mummy.md) if the target is [Frightened](../conditions/frightened.md).
- [**Opportunity Attack**](../features/passive/opportunity-attack.md)Attack an enemy moving out of reach.

## Technical

### UID

`S_WYR_Circus_FacePainter`

### UUID

`1138b56d-1cd2-4c7b-9147-ea77709a85bd`

### Stats

`Mummy`

### Trs.

`WYR_Circus_FacePainter`

**Zara the Mummy** is a [Mummy](https://bg3.wiki/wiki/Mummy_(race)) [trader](../core-rules/traders.md) at the [Circus of the Last Days](../locations/circus-of-the-last-days.md). She sells dyes and disguise kits, though her intentions as a trader are hidden behind muffled grunts.

> “ Mmhm. Mmmhm? „

— Zara attempting to communicate with the party

## Involvement

Zara is at her tent at the [Circus of the Last Days](../locations/circus-of-the-last-days.md) in [Rivington](../locations/rivington.md) at X: -52 Y: -75. The words that attempt to escape her desiccated, undead, presumably tongueless mouth are indecipherable.

Understanding her requires passing one of the following ability checks:

[1]

- [WISDOM] *Try to interpret her hand movements.* (DC 10)
- [DETECT THOUGHTS] [WISDOM] *Read her thoughts, trying to glean her intentions.*
  -
    - **Zara**: Does this arsehole not understand Common?! DO. YOU. WANT. TO. BUY. FACE-PAINTS?
- [BERSERKER] [INTIMIDATION] ***ROAAAAR!*** (DC 10)
- [BARBARIAN] [INTIMIDATION] *Grunt back menacingly at the mummy.* (DC 10)

Neither of these checks are actually required in order to access her trade inventory, as it is still possible to press the 'Trade' button in the lower-left corner during dialogue to access her wares at any point.

## Trade inventory

*Corresponds to `WYR_Circus_FacePainter`*

- [Disguise Kit](../items/consumables/disguise-kit.md)
- [Face-Painting Kit](../items/consumables/face-painting-kit.md) - 4x - one for every present party member should they go directly into fighting [Dribbles](dribbles.md).
- [Scroll of Disguise Self](../items/consumables/scroll-of-disguise-self.md)

She also pulls additional stock from the [Dye Subtable](../items/dyes/dye-subtable.md).

Zara behaves exactly like [Withers](withers.md) when it comes to [stealing](../core-rules/skills/sleight-of-hand.md): whether successful or not, Zara does not react or search for the offending character, nor does she call upon authorities to do so; if a [dexterity](../core-rules/abilities/dexterity.md) skill check is failed at any time while trying to steal from her, she does not react, and the player character can continue trying until they succeed.

## Combat

Zara has abilities typical of a regular [Mummy](../races/mummy.md).

### Attacks and actions

[Dreadful Glare](../features/actions/dreadful-glare.md) (Action)

Affix a target with your baleful gaze to [Frighten](../conditions/frightened.md) it.

- [WIS](../core-rules/abilities/wisdom.md) [Save](../core-rules/saving-throws.md)
- Range: 18 m (60 ft)
- Recharge: Per turn

[Multiattack](../features/actions/multiattack-mummy.md) (Action)

Aim multiple attacks at a target that is [Frightened](../conditions/frightened.md). Each one deals 2d6 [Bludgeoning](../core-rules/damage-types/bludgeoning.md) and 3d6 [Necrotic](../core-rules/damage-types/necrotic.md) damage.

- Melee: 1.5 m (5 ft)
- Recharge: Per turn

[Rotting Fist](../features/actions/rotting-fist.md) (Action)

Drive your fist into a foe and possibly afflict them with [Mummy Rot](../conditions/mummy-rot.md).

- [CON](../core-rules/abilities/constitution.md) [Save](../core-rules/saving-throws.md)
- Melee: 1.5 m (5 ft)

## Notes and references

1. ↑ Dialogue file: [Act3/Wyrm/WYR_Circus_FacePainter](https://dialog.moxifer.com/dialog/Act3/Wyrm/WYR_Circus_FacePainter.html)
