---
id: wild-shape-badger
title_en: 'Wild Shape: Badger'
title_ko: '야생 변신: 오소리'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Badger
source_revision: 414424
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Wild Shape actions
uids:
- Shout_WildShape_Badger
properties:
  Cost: Action + Wild Shape Charge
---

# 야생 변신: 오소리 (Wild Shape: Badger)

**야생 변신: 오소리**는 [드루이드](../../classes/druid.md)가 쓸 수 있는 [야생 변신](wild-shape.md) 형상이다.

## 설명

땅속으로 [땅굴 파기](burrow-badger.md)를 할 수 있는 거대 오소리의 모습을 취합니다. 오소리는 시작 생명력이 13 [생명력](../../core-rules/hit-points.md)이며 드루이드 레벨 2마다 늘어납니다.

동물 형상인 동안에는 말하거나 주문을 시전할 수 없습니다. [지능](../../core-rules/abilities/intelligence.md), [지혜](../../core-rules/abilities/wisdom.md), [매력](../../core-rules/abilities/charisma.md) 수치를 제외하고 야수 형상의 특성을 그대로 갖게 됩니다.

야수 형상의 [생명력](../../core-rules/hit-points.md)이 0이 되면 원래 모습으로 돌아갑니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [야생 변신 충전](../other/wild-shape-charge.md)

## 상위 레벨에서

오소리 형상의 생명력과 피해는 아래 표와 같이 드루이드 레벨에 따라 늘어난다:

| 드루이드 레벨 | 생명력 | [물기](bite-badger.md) | [발톱](claws-badger.md) |  |
|---|---|---|---|---|
| 2 | 13 | 0 | 0 |  |
| 4 | 17 | +1d6 | +1d6 |  |
| 6 | 22 | +1d6 | +1d6 |  |
| 8 | 29 | +1d8 | +1d8 |  |
| 10 | 37 | +1d8 | +1d8 |  |
| 12 | 49 | +1d10 | +1d10 |  |

## 기술 정보

UID

`Shout_WildShape_Badger`

주문 플래그

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), UnavailableInDialogs

## 상태: 야생 변신: 오소리

**[야생 변신: 오소리](../../conditions/wild-shape-badger-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 오소리로 야생 변신한 상태

### 크리처: 오소리

| [근력](../../core-rules/abilities/strength.md) **14** (+2) | [민첩](../../core-rules/abilities/dexterity.md) **10** | [건강](../../core-rules/abilities/constitution.md) **15** (+2) |
|---|---|---|
| 생명력 | 생명력 | 13 |
| 방어력 | 방어력 | 10 |

- **[물기](bite-badger.md) (행동)**: 대상을 뭅니다.

- **[발톱](claws-badger.md) (행동)**: 치명적인 발톱을 휘두릅니다.

- **[땅굴 파기](burrow-badger.md) (행동 + 이동 속도)**: 땅속으로 파고들어 대상 위치에서 솟아오르며, 근처 크리처를 [넘어짐](../../conditions/prone.md) 상태로 만들 수 있습니다.

- **[야생 변신 해제](dismiss-wild-shape.md)**: 야생 변신을 해제하고 원래 모습으로 돌아갑니다.

- **[달빛 치유](lunar-mend.md) (추가 행동 + 1레벨 주문 슬롯)**: 야생 변신한 동안 [주문 슬롯](../../spells/spells.md)을 소모해 [생명력](../../core-rules/hit-points.md)을 회복합니다. 주문 슬롯 레벨당 1d8 [생명력](../../core-rules/hit-points.md)을 회복합니다.

## 습득 방법

클래스:

- 클래스 레벨 2: [드루이드](../../classes/druid.md)

이 주문은 다음 주문의 변형이다:<br>[야생 변신](wild-shape.md)
