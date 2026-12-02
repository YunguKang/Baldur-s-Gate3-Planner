---
id: moonmote
title_en: Moonmote
title_ko: 달빛 티끌
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Moonmote
source_revision: 320852
source_lastmod: '2026-11-28T13:27:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Evocation spells
- Actions
- Bugs
uids:
- Target_SHA_SeluneBlessing_Moonfire
properties:
  Cost: Action
  Details:
  - 'Range: 18 m (60 ft)'
  - 'AoE: 9 m (30 ft) Radius'
  - 'Creates Area: Dancing Lights'
  - 'Recharge: Long rest'
  - Concentration
---

# 달빛 티끌 (Moonmote)

**달빛 티끌**은 [소마법 (방출술)](../spells.md)이다. [셀루네의 밤의 창](../../equipment/weapons/selunes-spear-of-night.md)으로 부여된다. 이 능력은 자신 주변 적의 이동을 줄이고 자신과 아군에게 추가 [광휘](../../core-rules/damage-types/radiant.md) 피해를 준다.

## 설명

달빛 같은 빛의 가닥으로 주변 범위를 밝혀 적의 이동을 어렵게 하고 아군의 피해를 강화합니다.

빛 안에 있는 적대적인 크리처는 각자 자기 턴이 시작될 때 지혜 [내성 굴림](../../core-rules/saving-throws.md)에 성공하지 못하면 빛이 비추는 범위를 [험지](../../conditions/difficult-terrain.md)로 취급해야 합니다. 빛 안에 있는 아군은 각자 근접 공격이 명중하면 1d4 [광휘](../../core-rules/damage-types/radiant.md) 피해를 추가로 줍니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 효과 범위: 9 m (30 ft) 반경
  - 범위 생성: 춤추는 빛
  - 재충전: [긴 휴식](../../core-rules/resting.md)
  - [집중](../../core-rules/concentration.md)

## 기술 정보

UID

`Target_SHA_SeluneBlessing_Moonfire`

주문 플래그

CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag))

## 상태: 셀루네의 축복: 달의 낙인

**[셀루네의 축복: 달의 낙인](https://bg3.wiki/wiki/Selune's_Blessing:_Lunar_Brand)**

- 공격이 1d4 [광휘](../../core-rules/damage-types/radiant.md) 피해를 추가로 준다.

## 상태: 셀루네의 축복: 달의 올가미

**[셀루네의 축복: 달의 올가미](https://bg3.wiki/wiki/Selune's_Blessing:_Moonsnare)**

[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([난이도](../../core-rules/dice-rolls.md) 14)

- [이동 속도](../../core-rules/resources.md)가 절반이 된다.

## 범위: 춤추는 빛

**[춤추는 빛](https://bg3.wiki/wiki/Dancing_Lights_(area))**지속 시간: 10턴효과 범위: 9 m (30 ft) 반경 9 m (30 ft) 반경을 밝힌다. 유형: [소환됨](../../core-rules/areas.md)

## 습득 방법

아이템으로 부여:

- [셀루네의 밤의 창](../../equipment/weapons/selunes-spear-of-night.md)

## 비고

- 셀루네의 축복: 달빛 티끌 오라라는 범위를 생성한다. 이 범위는 안에 있는 크리처에게 셀루네의 축복: 달의 낙인과 셀루네의 축복: 달의 올가미를 적용하며 10턴 동안 지속된다.

## 버그

- 주문 툴팁에는 이 오라가 근접 공격에만 적용된다고 적혀 있지만, 상태 툴팁에는 이 오라가 "공격"에 적용된다고 적혀 있다. 실제로는 무기 공격과 비무장 공격에 적용되며, 공격이기도 한 주문에는 적용되지 않는다.
