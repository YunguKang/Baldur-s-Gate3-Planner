---
id: ensnaring-strike
title_en: Ensnaring Strike
title_ko: 올가미 타격
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Ensnaring_Strike
source_revision: 437999
source_lastmod: '2026-11-28T13:23:48Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Strength saving throws
- Actions
- Bonus actions
- Sources of Piercing damage
uids:
- Projectile_EnsnaringStrike_Container
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 1 Spell Slot
  'Damage: 1~6': Normal weapon damage + 1d6 Piercing (Per turn)
  Details:
  - Attack Roll
  - STR Save (Spell save DC)
  - Concentration
---

# 올가미 타격 (Ensnaring Strike)

**올가미 타격**은 [1레벨 소환술 주문](../spells.md)이다. 이 주문으로 주문시전자는 무기 공격으로 적을 가시 덩굴에 옭아매고 턴마다 [관통](../../core-rules/damage-types/piercing.md) 피해를 줄 수 있다.

## 설명

공격으로 가시 덩굴을 소환해 대상을 [올가미에 걸림](../../conditions/ensnared-ensnaring-strike.md) 상태로 만들 수 있습니다.

올가미에 걸림 상태의 크리처는 이동할 수 없고 각 턴이 시작될 때 1d6 [관통](../../core-rules/damage-types/piercing.md) 피해를 받습니다. 아군이 [돕기](../../features/actions/help.md) 행동을 사용해 덩굴을 뜯어내려 시도할 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **명중 시 비용**: [추가 행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **피해: 1~6**: 일반 무기 피해+ 1d6 [관통](../../core-rules/damage-types/piercing.md) (턴마다)
- **세부 정보**
  - [명중 굴림](../../core-rules/attacks.md)
  - [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): [올가미에 걸림](../../conditions/ensnared-ensnaring-strike.md) 상태가 레벨마다 [관통](../../core-rules/damage-types/piercing.md) 피해를 1d6 추가로 준다.

## 기술 정보

UID

`Projectile_EnsnaringStrike_Container`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 변형

- [올가미 타격 (원거리)](ensnaring-strike-ranged.md)
- [올가미 타격 (근접)](ensnaring-strike-melee.md)

## 상태: 올가미에 걸림 (올가미 타격)

**[올가미에 걸림](../../conditions/ensnared-ensnaring-strike.md)**

지속 시간: 10턴

- 이동할 수 없고 턴마다 1d6 [관통](../../core-rules/damage-types/piercing.md) 피해를 받는다.
- 이 크리처에 대한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 얻고, 이 크리처의 명중 굴림과 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)은 [불리점](../../core-rules/advantage.md)을 받는다.
- [돕기](../../features/actions/help.md)를 받으면 해제된다.

## 습득 방법

클래스:

- 클래스 레벨 2: [레인저](../../classes/ranger.md)
- 클래스 레벨 3: [선조의 맹세](../../classes/subclasses/oath-of-the-ancients.md) (맹세 주문)

## 비고

- 올가미 타격은 [추가 공격](../../features/passive/extra-attack.md)을 발동시킨다.
- 올가미 타격은 [현상금 사냥꾼](../../features/passive/bounty-hunter.md)이나 [날 선 올가미 흉갑](../../equipment/armour/sharpened-snare-cuirass.md)과 잘 어울린다.
