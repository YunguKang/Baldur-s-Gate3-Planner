---
id: wall-of-thorns
title_en: Wall of Thorns
title_ko: 가시 벽
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-6
source_url: https://bg3.wiki/wiki/Wall_of_Thorns
source_revision: 382730
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Conjuration spells
- Dexterity saving throws
- Actions
- Sources of Piercing damage
- Bugs
uids:
- Wall_WallOfThorns
properties:
  Cost: Action + Level 6 Spell Slot
  'Damage: 7~56': 7d8 Piercing
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Wall of Thorns'
  - Concentration
---

# 가시 벽 (Wall of Thorns)

**가시 벽**은 [6레벨 소환술 주문](../spells.md)이다. 주문시전자가 가시덤불 벽을 소환해, 범위 안에 있거나 지나가려는 크리처를 휘감고 피해를 줄 수 있게 해 준다.

## 설명

[휘감는](../../conditions/entangled.md) 덩굴에 둘러싸인, 유연하게 뒤틀린 가시 벽을 만듭니다.

크리처는 벽을 통과할 수 있지만 턴마다 7d8 [관통](../../core-rules/damage-types/piercing.md) 피해를 받고, [이동 속도](../../core-rules/resources.md)가 사분의 일로 줄어듭니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [6레벨 주문 슬롯](../spells.md)
- **피해: 7~56**: 7d8 [관통](../../core-rules/damage-types/piercing.md)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 18 m (60 ft)
  - 범위 생성: 가시 벽
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Wall_WallOfThorns`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 범위: 가시 벽

**[가시 벽](https://bg3.wiki/wiki/Wall_of_Thorns_(area))**지속 시간: 60턴 거대하고 뒤틀린 가시가 땅에서 솟아났다. 턴마다 7d8 [관통](../../core-rules/damage-types/piercing.md) 피해를 주고, 그 사이를 걸어가는 모든 크리처의 [이동 속도](../../core-rules/resources.md)를 사분의 일로 줄인다. 유형: [소환됨](../../core-rules/areas.md) 상태: 가시 벽 **[가시 벽](https://bg3.wiki/wiki/Wall_of_Thorns_(condition))**[민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) • 유연하게 뒤틀린 가시 벽을 지나가는 중이다. • 벽 안에 있는 동안 영향을 받은 개체의 [이동 속도](../../core-rules/resources.md)는 사분의 일이 되고, 턴마다 7d8 [관통](../../core-rules/damage-types/piercing.md) 피해를 받는다. 상태: 험지 **[험지](../../conditions/difficult-terrain.md)** • [이동 속도](../../core-rules/resources.md) 절반

## 습득 방법

클래스:

- 클래스 레벨 11: [드루이드](../../classes/druid.md)

사용하는 크리처: [하버드 윌로비 (자연의 복수)](https://bg3.wiki/wiki/Harvard_Willoughby_(Nature's_Vengeance))

## 비고

- 이 주문은 처음 지정한 지점에서 두 번째로 지정한 지점까지 최대 36 m (120 ft) 길이의 벽을 만든다. 벽의 폭은 4 m (13 ft)이다.

## 버그

- 게임 내 툴팁에는 지속 시간이 1턴이라고 나오지만 이는 틀렸다. [긴 휴식](../../core-rules/resting.md) 전까지 지속될 수 있다.
- 가시 벽의 주문 내성 난이도는 3으로, 휘감는 덩굴은 12로 고정되어 있다.
- 이동 속도가 사분의 일이 아니라 절반으로 줄어든다.
