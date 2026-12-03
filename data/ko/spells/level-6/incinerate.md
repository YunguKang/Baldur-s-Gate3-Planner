---
id: incinerate
title_en: Incinerate
title_ko: 소각
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-6
source_url: https://bg3.wiki/wiki/Incinerate
source_revision: 438412
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Evocation spells
- Dexterity saving throws
- Actions
- Sources of Fire damage
- Bugs
uids:
- Target_LOW_Raphael_FlameFury
properties:
  Cost: Action
  'Damage: 8~64': 8d8 Fire
  Details:
  - 'DEX Save (DC 15) (On Save: Target still takes half damage.)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Creates Area: Fire'
---

# 소각 (Incinerate)

**소각**은 [6레벨 방출술 주문](../spells.md)이다. [라파엘](https://bg3.wiki/wiki/Raphael)이 [영혼 충전](https://bg3.wiki/wiki/Soul_Charges) 두 개를 써서 시전할 수 있으며, 범위에 8d8 [화염](../../core-rules/damage-types/fire.md) 피해를 준다. 파티원은 배울 수 없다.

## 설명

[영혼](https://bg3.wiki/wiki/Soul_Charges_(condition)) 2개를 소모하여 대상을 악의에 찬 불길로 휘감습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 8~64**: 8d8 [화염](../../core-rules/damage-types/fire.md)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([난이도](../../core-rules/dice-rolls.md) 15) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 효과 범위: 3 m (10 ft) 반경
  - 범위 생성: 화염

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_LOW_Raphael_FlameFury`

주문 플래그

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 범위: 화염

**[화염](../../core-rules/surfaces/fire-surface.md)**지속 시간: 2턴효과 범위: 3 m (10 ft) 반경 턴마다 1d4 [화염](../../core-rules/damage-types/fire.md) 피해를 준다. 유형: [지면 효과](../../core-rules/areas.md) 상태: 연소 **[연소](../../conditions/burning.md)**지속 시간: 1턴 • 턴마다 1d4 [화염](../../core-rules/damage-types/fire.md) 피해를 받는다.

## 습득 방법

사용하는 크리처: [라파엘](https://bg3.wiki/wiki/Raphael)

## 버그

- 게임 내 툴팁이 잘못되어 있어, 이 주문에 [영혼 충전](https://bg3.wiki/wiki/Soul_Charges) 두 개가 든다는 점이 표시되지 않는다.
