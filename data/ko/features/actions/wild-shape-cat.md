---
id: wild-shape-cat
title_en: 'Wild Shape: Cat'
title_ko: '야생 변신: 고양이'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Cat
source_revision: 424914
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Wild Shape actions
uids:
- Shout_WildShape_Cat
properties:
  Cost: Action + Wild Shape Charge
---

# 야생 변신: 고양이 (Wild Shape: Cat)

**야생 변신: 고양이**는 [드루이드](../../classes/druid.md)가 쓸 수 있는 [야생 변신](wild-shape.md) 형상이다.

## 설명

눈에 띄지 않게 다닐 수 있고 [야옹](meow.md)으로 적의 주의를 끌 수 있는 고양이의 모습을 취합니다. 고양이의 [생명력](../../core-rules/hit-points.md)은 2입니다.

동물 형상인 동안에는 말하거나 주문을 시전할 수 없습니다. [지능](../../core-rules/abilities/intelligence.md), [지혜](../../core-rules/abilities/wisdom.md), [매력](../../core-rules/abilities/charisma.md) 수치를 제외하고 야수 형상의 특성을 그대로 갖게 됩니다.

야수 형상의 [생명력](../../core-rules/hit-points.md)이 0이 되면 원래 모습으로 돌아갑니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [야생 변신 충전](../other/wild-shape-charge.md)

## 상위 레벨에서

고양이 형상의 피해는 아래 표와 같이 드루이드 레벨에 따라 늘어난다:

| 드루이드 레벨 | 생명력 | [발톱](claws-cat.md) |  |
|---|---|---|---|
| 4 | 2 | +1d4 |  |
| 8 | 2 | +1d6 |  |
| 12 | 2 | +1d8 |  |

## 기술 정보

UID

`Shout_WildShape_Cat`

주문 플래그

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), UnavailableInDialogs

## 상태: 야생 변신: 고양이

**[야생 변신: 고양이](../../conditions/wild-shape-cat-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 고양이로 야생 변신한 상태

### 크리처: 고양이 (야생 변신)

| [근력](../../core-rules/abilities/strength.md) **6** (-2) | [민첩](../../core-rules/abilities/dexterity.md) **15** (+2) | [건강](../../core-rules/abilities/constitution.md) **10** |
|---|---|---|
| 생명력 | 생명력 | 2 |
| 방어력 | 방어력 | 12 |
| 크기 | 크기 | 초소형 |

- **[발톱](claws-cat.md) (행동)**: 치명적인 발톱을 휘두릅니다.

- **[야생 변신 해제](dismiss-wild-shape.md)**: 야생 변신을 해제하고 원래 모습으로 돌아갑니다.

- **[달빛 치유](lunar-mend.md) (추가 행동 + 1레벨 주문 슬롯)**: 야생 변신한 동안 [주문 슬롯](../../spells/spells.md)을 소모해 [생명력](../../core-rules/hit-points.md)을 회복합니다. 주문 슬롯 레벨당 1d8 [생명력](../../core-rules/hit-points.md)을 회복합니다.

- **[야옹](meow.md) (행동)**: 근처 크리처의 주의를 끌어 자신에게 가까이 오게 합니다.

## 습득 방법

클래스:

- 클래스 레벨 2: [드루이드](../../classes/druid.md)

이 주문은 다음 주문의 변형이다:<br>[야생 변신](wild-shape.md)

## 비고

- 이 야생 변신은 크기가 초소형이다. 곳곳에서 캐릭터들이 몸이 너무 커서 지나갈 수 없다고 말하는 좁은 통로나 굴을 발견하게 되는데, 고양이 형상의 드루이드는 이런 통로를 지나갈 수 있다. 덕분에 여러 새로운 숨겨진 지역(또는 위험한 지역을 우회하는 다른 길)에 접근할 수 있다.
