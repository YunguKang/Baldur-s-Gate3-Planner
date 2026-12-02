---
id: duke-ravengards-longsword
title_en: Duke Ravengard's Longsword
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Duke_Ravengard's_Longsword
source_revision: 418019
source_lastmod: '2026-11-25T16:29:48Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon pages with galleries
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Longswords
- Rare items
- Charisma set
- Modify Ability Score set
- Sources of Slashing damage
- Healing set
uids:
- MAG_WYRM_Commander_Longsword
- 06fbf04c-41be-4709-91df-76b4cbc9ccf5
- MAG_WYRM_Commander_Longsword
properties:
  One-handed damage: 1d8 + 1 (2~9) + Strength modifier Slashing
  Two-handed damage: 1d10 + 1 (2~11) + Strength modifier Slashing
  Details:
  - Longswords
  - 'Rarity: Rare'
  - 'Enchantment: + 1'
  - Versatile
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 1.35 kg (2.7 lb)'
  - 'Price: 250 gp'
  - UID MAG_WYRM_Commander_Longsword UUID 06fbf04c-41be-4709-91df-76b4cbc9ccf5 Stats MAG_WYRM_Commander_Longsword
---

# Duke Ravengard's Longsword

Duke Ravengard's Longsword is a rare +1 [Longsword](../other/longswords.md) which increases the wielder's [Charisma](../../core-rules/abilities/charisma.md) by +2 and can also grant allies temporary hit points based on their respective Charisma modifiers.

Cradling his newborn son awkwardly, the Duke's face pulled into a rictus of misery. His love Francesca smiled at him, briefly, and died. He stared at her until the boy cried, and he told the boy it would be all right, though he himself did not believe it.

## Properties

- **One-handed damage**: 1d8 + 1 (2~9) + [Strength modifier](../../core-rules/damage.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Two-handed damage**: 1d10 + 1 (2~11) + [Strength modifier](../../core-rules/damage.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - [Longswords](../other/longswords.md)
  - Rarity: Rare
  - Enchantment: **+ 1**
  - [Versatile](../weapon-properties/versatile.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 1.35 kg (2.7 lb)
  - Price: 250 gp
  - UID `MAG_WYRM_Commander_Longsword` UUID `06fbf04c-41be-4709-91df-76b4cbc9ccf5` Stats `MAG_WYRM_Commander_Longsword`

### Special

**The holder of this item gains:**

- **[Charisma](../../core-rules/abilities/charisma.md)** +2

- **[Commander's Strike](../../features/actions/commanders-strike.md) (Action + Bonus Action)**: Direct an ally to strike a foe. The ally uses a reaction on their next turn to make a [weapon attack](../../features/actions/commanders-strike-attack.md). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Stirring Execution](../../features/passive/stirring-execution.md)**: When you kill an enemy, allies within 9 m (30 ft) gain [temporary hit points](../../core-rules/hit-points.md) equal to your*[[See: Bugs](../../features/passive/stirring-execution.md)]* Charisma [Modifier](../../core-rules/abilities.md) (minimum 1).

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Lacerate](../../features/actions/lacerate.md) (Action)**: Slash at your target's vital points to make it [Bleed](../../conditions/bleeding.md). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Pommel Strike](../../features/actions/pommel-strike.md) (Bonus Action)**: Make a non-lethal attack against an enemy and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Rush Attack](../../features/actions/rush-attack.md) (Action)**: Charge forward and attack the first enemy in your way, possibly pushing them [Off Balance](https://bg3.wiki/wiki/Off_Balance_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Wyrm's Rock Fortress](../../locations/wyrms-rock-fortress.md): Carried by [Duke Ulder Ravengard](../../creatures/ulder-ravengard.md) at the audience hall
- [Campsite (Act Three)](https://bg3.wiki/wiki/Campsite_(Act_Three)): Carried by [Duke Ulder Ravengard](../../creatures/ulder-ravengard.md) if he is present

## Notes

- The sword can be acquired by casting [Command: Drop](https://bg3.wiki/wiki/Command:_Drop) on Duke Ravengard.
  - If acquired after Ravengard's rescue from the [Iron Throne](../../locations/iron-throne.md), the spell must be cast by a character who is not considered an ally: Either by a companion that was not part of the original [rescue party](https://bg3.wiki/wiki/The_Grand_Duke#The_Iron_Throne), or by using [Disguise Self](../../spells/level-1/disguise-self.md). [Wyll](../../creatures/wyll.md) permanently leaves the party and turns hostile if the Duke notices his sword being stolen. This can be prevented by immediately leaving the camp after picking up the sword.
  - If acquired immediately after Gortash's installation as Grand Duke, [Disguise Self](../../spells/level-1/disguise-self.md) is not needed, but it is advisable for both the caster and party member picking up the sword to remain [Invisible](../../conditions/invisible.md).
- The Charisma bonus from the sword is uncapped, meaning that the bonus [does not stack](../../core-rules/abilities.md) with other capped Charisma bonuses when Charisma is above any of those caps.

## Bugs

*Bugs included from [Stirring Execution](../../features/passive/stirring-execution.md):*

- The temporary hit points are actually based on the Charisma modifiers of the characters *receiving* them, not the character delivering the killing blow with this sword. The minimum of 1 still applies.

- The temporary hit points only have a `StackPriority` of 1, and as such are overridden by any other source of temporary hit points which have a `StackPriority` of 1 or higher, even if the new source is of a lesser value.
