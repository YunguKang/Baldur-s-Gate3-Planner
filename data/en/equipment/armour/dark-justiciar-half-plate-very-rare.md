---
id: dark-justiciar-half-plate-very-rare
title_en: Dark Justiciar Half-Plate (Very Rare)
section: equipment/armour
source_url: https://bg3.wiki/wiki/Dark_Justiciar_Half-Plate_(Very_Rare)
source_revision: 417526
source_lastmod: '2026-11-25T16:31:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Equipment pages with galleries
- Bugs
- Medium Armour
- Very rare items
- Pristine Dark Justiciar set
- Sources of damage reduction
- Sources of Necrotic damage
uids:
- UNI_SHA_Shadowheart_JusticiarArmor_HalfPlate
- 742d43ff-b74d-4cbe-9554-51773bbccdc2
- UNI_DarkJusticiarArmor_HalfPlate
- ARM_Shadowheart_Dark_Justiciar_Body_A
- ARM_Shadowheart_Dark_Justiciar_Pants_A
---

# Dark Justiciar Half-Plate (Very Rare)

> See also: [Dark Justiciar Half-Plate (Rare)](dark-justiciar-half-plate-rare.md)

**[Dark Justiciar Half-Plate](https://bg3.wiki/wiki/Dark_Justiciar_Half-Plate)** is a very rare [Medium Armour](armour.md) that grants [Advantage](../../core-rules/advantage.md) on [Stealth](../../core-rules/skills/stealth.md) checks while [Obscured](../../core-rules/obscurity.md) in shadow. It also grants [Advantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md), allows its wearer to cast [Shield of Faith](../../spells/level-1/shield-of-faith.md) once per [Long Rest](../../core-rules/resting.md), and reduces damage while [Shield of Faith](../../spells/level-1/shield-of-faith.md) is active on its wearer.

[Shar's](../../creatures/shar.md) aspect winds its way though the patterns and pauldrons of this half plate, and any light cast nearby seems to almost quiver away from it, afraid. For even the light knows that the clank of this armour is swiftly followed by the [Dark Justiciar's](../../races/dark-justiciar.md) silent blade.

## Properties

17

[Armour Class](../../core-rules/armour-class.md) + [Dexterity modifier](../../core-rules/abilities/dexterity.md) *(max +2)*

- [Medium Armour](armour.md)
- Required Proficiency: [Medium Armour](armour.md)
- Rarity: Very rare
- Weight: 12 kg (24 lb)
- Price: 2900 gp
- UID `UNI_SHA_Shadowheart_JusticiarArmor_HalfPlate` UUID `742d43ff-b74d-4cbe-9554-51773bbccdc2` Stats `UNI_DarkJusticiarArmor_HalfPlate` File `ARM_Shadowheart_Dark_Justiciar_Body_A`
- File `ARM_Shadowheart_Dark_Justiciar_Pants_A`

### Special

The wearer of this item gains:

- [Advantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).

- **[Shar's Aegis](../../spells/level-1/shars-aegis.md) (Bonus Action)**: Cast as a level 1 spell (Recharge: [Long rest](../../core-rules/resting.md).)

- **[Shar's Umbrae](../../features/passive/shars-umbrae.md)**: While [obscured](../../core-rules/obscurity.md), the wearer has [Advantage](../../core-rules/advantage.md) on [Stealth Checks](../../core-rules/skills/stealth.md).

- **[Shar's Protection](../../features/passive/shars-protection.md)**: While the wearer has [Shield of Faith](../../conditions/shield-of-faith-condition.md) active, reduce all incoming damage by 2 and reflect damage received back at the attacker, who takes 1d4 [Necrotic](../../core-rules/damage-types/necrotic.md) damage.

## Where to find

- [Shadowfell](https://bg3.wiki/wiki/Shadowfell) X: -604 Y: -1431: Awarded to [Shadowheart](../../creatures/shadowheart.md) for killing the [Nightsong](../../creatures/aylin.md)

## Bugs

*Bugs included from [Shar's Umbrae](../../features/passive/shars-umbrae.md):*

- Shar's Umbrae applies its Advantage on Stealth checks without any obscurity level checks, even if in a [Clear Area](https://bg3.wiki/wiki/Clear_Area_(condition)).

*Bugs included from [Shar's Protection](../../features/passive/shars-protection.md):*

- If a a wearer of this item with [Sharran Retribution](https://bg3.wiki/wiki/Sharran_Retribution_(condition)) casts [Warding Bond](../../spells/level-2/warding-bond.md) on an ally, when that ally takes damage, it may trigger an infinite Necrotic damage loop. This loop continues until either the ally or the caster dies; however, if both characters have enough hit points to survive the cycle for an extended period, the game usually freezes or crashes.
- Even though Shar's Protection is not listed as a passive feature on [Dark Justiciar Half-Plate (Rare)](dark-justiciar-half-plate-rare.md), casting [Shar's Aegis](../../spells/level-1/shars-aegis.md) with that armour equipped still applies [Sharran Retribution](https://bg3.wiki/wiki/Sharran_Retribution_(condition)) to the wearer. However, only the damage reduction effect is functional.
