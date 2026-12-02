---
id: wall-of-ice
title_en: Wall of Ice
title_ko: 얼음 벽
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-6
source_url: https://bg3.wiki/wiki/Wall_of_Ice
source_revision: 316182
source_lastmod: '2026-11-28T13:24:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Evocation spells
- Spells that can be transcribed
- Dexterity saving throws
- Actions
- Sources of Cold damage
uids:
- Wall_WallOfIce
properties:
  Cost: Action + Level 6 Spell Slot
  'Damage: 20~120': 10d6 Cold + 10d6 Cold (When the wall breaks)
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Wall of Ice'
  - Concentration
---

# 얼음 벽 (Wall of Ice)

**얼음 벽**은 [6레벨 방출술 주문](../spells.md)이다. 근처에 있는 모든 이에게 강한 냉기 피해를 주는 얼음 벽을 만든다.

## 설명

단단한 얼음 벽을 세워, 그 자리에 서 있는 모든 이에게 10d6의 [냉기](../../core-rules/damage-types/cold.md) 피해를 줍니다.

얼음이 부서지면 [혹한의 공기 구름](https://bg3.wiki/wiki/Ice_Cloud)이 남아, 안에 있는 크리처에게 턴마다 10d6의 [냉기](../../core-rules/damage-types/cold.md) 피해를 줍니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [6레벨 주문 슬롯](../spells.md)
- **피해: 20~120**: 10d6 [냉기](../../core-rules/damage-types/cold.md)+ 10d6 [냉기](../../core-rules/damage-types/cold.md) (벽이 부서질 때)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 절반의 피해를 받는다.)
  - 사거리: 18 m (60 ft)
  - 범위 생성: 얼음 벽
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Wall_WallOfIce`

주문 플래그

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 범위: 얼음 벽

**[얼음 벽](https://bg3.wiki/wiki/Wall_of_Ice_(area))** 지속 시간: 10턴 효과 범위: 직선 9 m (30 ft) 단단한 얼음으로 된 기둥입니다. 얼음이 부서지면 혹한의 공기 구름이 남아, 안에 있는 크리처에게 턴마다 10d6의 [냉기](../../core-rules/damage-types/cold.md) 피해를 줍니다. 유형: [소환됨](../../core-rules/areas.md)

## 습득 방법

클래스:

- 클래스 레벨 11: [위저드](../../classes/wizard.md)

그 밖의 습득 방법:

- [6레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [얼음 벽 두루마리](https://bg3.wiki/wiki/Scroll_of_Wall_of_Ice)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 최초 피해의 주문 내성 난이도는 15(민첩)로 고정되어 있고, 얼음 구름 피해의 주문 내성 난이도는 16(건강)으로 고정되어 있다. 주문 내성 난이도는 시전자의 장비나 영약이 주는 난이도 보너스로 수정되지 않는다.
