---
id: sunlight-hypersensitivity
title_en: Sunlight Hypersensitivity
section: features/passive
source_url: https://bg3.wiki/wiki/Sunlight_Hypersensitivity
source_revision: 433308
source_lastmod: '2026-11-28T13:22:51Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- SunlightHypersensitivity
---

# Sunlight Hypersensitivity

**Sunlight Hypersensitivity** is a passive feature that causes a creature to take [Radiant](../../core-rules/damage-types/radiant.md) damage, and have attack roll and ability check disadvantage while in sunlight.

## Description

This creature takes 20 [Radiant](../../core-rules/damage-types/radiant.md) damage if it starts its turn in sunlight. While sunlit, it has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).

## Technical details

UID

`SunlightHypersensitivity`

Property flags: Highlighted

Stats functor context: `OnObscurityChanged`, `OnStatusApplied`

## Condition: Sunlight Hypersensitivity

**[Sunlight Hypersensitivity](../../conditions/sunlight-hypersensitivity-condition.md)**

- This creature takes 20 Radiant damage if it starts its turn in sunlight. While sunlit, it has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).

## How to learn

Used by creatures:

- [Andrik](../../creatures/andrik.md), [Antwun Dufay](../../creatures/antwun-dufay.md), [Aurelia](../../creatures/aurelia.md), [Cazador Szarr](../../creatures/cazador-szarr.md), [Chessa](../../creatures/chessa.md), [Dalyria](../../creatures/dalyria.md), [Gondlemead](../../creatures/gondlemead.md), [Hapdim](../../creatures/hapdim.md), [Kass](../../creatures/kass.md), [Leon](../../creatures/leon.md), [Misha](../../creatures/misha.md), [Petras](../../creatures/petras.md), [Sebastian](../../creatures/sebastian.md), [Vanja](../../creatures/vanja.md), [Violet](../../creatures/violet.md), [Wensleydale](../../creatures/wensleydale.md), [Yousen](../../creatures/yousen.md)

## Bugs

- This passive only imposes disadvantage when the target is in sunlight. The attacking creature with the passive can stand in sunlight without any negative effect.

## Brief preview

In sunlight, takes [radiant](../../core-rules/damage-types/radiant.md) damage and has [disadvantage](../../core-rules/advantage.md) on [attacks](../../core-rules/attacks.md) and [ability checks](../../core-rules/abilities.md).
