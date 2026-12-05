---
id: wild-shape-spider
title_en: 'Wild Shape: Spider'
title_ko: '야생 변신: 거미'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Spider
source_revision: 415235
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Wild Shape actions
uids:
- Shout_WildShape_Spider
properties:
  Cost: Action + Wild Shape Charge
---

# 야생 변신: 거미 (Wild Shape: Spider)

**야생 변신: 거미**는 [드루이드](../../classes/druid.md)가 사용할 수 있는 [야생 변신](wild-shape.md) 형태이다.

## 설명

적을 [거미줄로 묶기](web-spider.md)할 수 있는 거대 거미의 모습을 취한다. 거대 거미는 [생명력](../../core-rules/hit-points.md) 20으로 시작하며, 드루이드 레벨이 둘 오를 때마다 증가한다.

동물 형태인 동안에는 말하거나 주문을 시전할 수 없다. [지능](../../core-rules/abilities/intelligence.md), [지혜](../../core-rules/abilities/wisdom.md), [매력](../../core-rules/abilities/charisma.md) 수치를 제외하고 야수 형태의 능력치를 따른다.

야수 형태의 [생명력](../../core-rules/hit-points.md)이 0이 되면 원래 모습으로 돌아간다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [야생 변신 충전](../other/wild-shape-charge.md)

## 상위 레벨에서

거미 형태의 생명력과 피해는 아래 표와 같이 드루이드 레벨에 따라 증가한다:

| 드루이드 레벨 | 생명력 | [맹독 물기](venomous-bite-spider-wild-shape.md) 추가 피해 |
|---|---|---|
| 2 | 20 | 0 |
| 4 | 26 | +1d6 |
| 6 | 34 | +1d6 |
| 8 | 44 | +1d8 |
| 10 | 57 | +1d8 |
| 12 | 74 | +1d10 |

## 기술 정보

UID

`Shout_WildShape_Spider`

주문 플래그

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), UnavailableInDialogs

## 상태: 야생 변신: 거대 거미

**[야생 변신: 거대 거미](../../conditions/wild-shape-giant-spider-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 거대 거미로 야생 변신함
- [거미줄에 걸림](../../conditions/enwebbed.md)과 [험지: 거미줄](../../conditions/difficult-terrain-web.md) 상태를 막는다
- 낙하 피해가 절반으로 줄어든다

### 크리처: 거대 거미

| [근력](../../core-rules/abilities/strength.md) **14** (+2) | [민첩](../../core-rules/abilities/dexterity.md) **16** (+3) | [건강](../../core-rules/abilities/constitution.md) **12** (+1) |
|---|---|---|
| 생명력 | 생명력 | 20 |
| 방어력 | 방어력 | 14 |

- **[거미류 도약](arachnid-jump.md) (추가 행동)**: 위, 아래, 건너편으로 도약한다. [근력](../../core-rules/abilities/strength.md)이 도약 거리에 영향을 준다. (재충전: 턴마다.)

- **[야생 변신 해제](dismiss-wild-shape.md)**: 야생 변신을 해제하고 원래 모습으로 돌아간다.

- **[달빛 치유](lunar-mend.md) (추가 행동 + 1레벨 주문 슬롯)**: 야생 변신 중에 [주문 슬롯](../../spells/spells.md)을 소모해 [생명력](../../core-rules/hit-points.md)을 회복한다. 주문 슬롯 레벨당 [생명력](../../core-rules/hit-points.md) 1d8을 회복한다.

- **[맹독 물기](venomous-bite-spider-wild-shape.md) (행동)**: 대상을 물어 1d8 + 민첩 수정치 [관통](../../core-rules/damage-types/piercing.md) 피해를 주고 [독](../../conditions/poisoned.md)에 걸리게 할 수 있다.

- **[거미줄](web-spider-wild-shape.md) (추가 행동)**: 두껍고 불에 잘 타는 거미줄을 뿜어 안에 있는 크리처를 느리게 하고 [거미줄에 걸림](../../conditions/enwebbed.md) 상태로 만들 수 있다.

## 습득 방법

클래스:

- 클래스 레벨 2: [드루이드](../../classes/druid.md)

이 주문은 다음 주문의 변형이다:<br>[야생 변신](wild-shape.md)

## 비고

- 거미로 야생 변신한 동안 드루이드는 [거미줄에 걸림](../../conditions/enwebbed.md)과 [거미줄](../../core-rules/surfaces/web-surface.md) 위를 걸을 때의 이동 페널티에 면역이다.
