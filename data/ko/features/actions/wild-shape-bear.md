---
id: wild-shape-bear
title_en: 'Wild Shape: Bear'
title_ko: '야생 변신: 곰'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Bear
source_revision: 424911
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Wild Shape actions
uids:
- Shout_WildShape_Combat_Bear_Polar
properties:
  Cost: Bonus Action + Wild Shape Charge
---

# 야생 변신: 곰 (Wild Shape: Bear)

> [야생 변신: 동굴곰](wild-shape-cave-bear.md)과 혼동하지 말 것

**야생 변신: 곰**은 [달의 회합](../../classes/subclasses/circle-of-the-moon.md) [드루이드](../../classes/druid.md)가 쓸 수 있는 [전투 야생 변신](combat-wild-shape.md) 형상이다.

## 설명

적을 [도발](goading-roar.md)해 자신을 공격하게 만들 수 있는 북극곰의 모습을 취합니다. 북극곰은 시작 생명력이 30 [생명력](../../core-rules/hit-points.md)이며 드루이드 레벨 2마다 늘어납니다.

동물 형상인 동안에는 말하거나 주문을 시전할 수 없습니다. [지능](../../core-rules/abilities/intelligence.md), [지혜](../../core-rules/abilities/wisdom.md), [매력](../../core-rules/abilities/charisma.md) 수치를 제외하고 야수 형상의 특성을 그대로 갖게 됩니다.

야수 형상의 [생명력](../../core-rules/hit-points.md)이 0이 되면 원래 모습으로 돌아갑니다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + [야생 변신 충전](../other/wild-shape-charge.md)

## 상위 레벨에서

곰 형상의 생명력과 피해는 아래 표와 같이 드루이드 레벨에 따라 늘어난다:

| 드루이드 레벨 | 생명력 | [발톱](claws-bear-wild-shape.md) 추가 피해 |
|---|---|---|
| 2 | 30 | 0 |
| 4 | 39 | +1d4 |
| 6 | 51 | +1d4 |
| 8 | 66 | +1d6 |
| 10 | 87 | +1d6 |
| 12 | 111 | +1d8 |

## 기술 정보

UID

`Shout_WildShape_Combat_Bear_Polar`

주문 플래그

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), UnavailableInDialogs

## 상태: 야생 변신: 북극곰

**[야생 변신: 북극곰](../../conditions/wild-shape-polar-bear-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 북극곰으로 야생 변신한 상태

### 크리처: 곰 (야생 변신)

| [근력](../../core-rules/abilities/strength.md) **19** (+4) | [민첩](../../core-rules/abilities/dexterity.md) **10** | [건강](../../core-rules/abilities/constitution.md) **16** (+3) |
|---|---|---|
| 생명력 | 생명력 | 30 |
| 방어력 | 방어력 | 12 |
| 크기 | 크기 | 대형 |

- **[발톱](claws-bear-wild-shape.md) (행동)**: 치명적인 발톱을 휘두릅니다.

- **[야생 변신 해제](dismiss-wild-shape.md)**: 야생 변신을 해제하고 원래 모습으로 돌아갑니다.

- **[도발의 포효](goading-roar.md) (행동)**: 근처 적에게 포효해 자신을 공격하도록 도발합니다.

- **[달빛 치유](lunar-mend.md) (추가 행동 + 1레벨 주문 슬롯)**: 야생 변신한 동안 [주문 슬롯](../../spells/spells.md)을 소모해 [생명력](../../core-rules/hit-points.md)을 회복합니다. 주문 슬롯 레벨당 1d8 [생명력](../../core-rules/hit-points.md)을 회복합니다.

## 습득 방법

클래스:

- 클래스 레벨 2: [달의 회합](../../classes/subclasses/circle-of-the-moon.md)

이 주문은 다음 주문의 변형이다:<br>[야생 변신](wild-shape.md)
