---
id: wild-shape-panther
title_en: 'Wild Shape: Panther'
title_ko: '야생 변신: 표범'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Panther
source_revision: 414433
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Wild Shape actions
uids:
- Shout_Wildshape_Panther
properties:
  Cost: Action + Wild Shape Charge
---

# 야생 변신: 표범 (Wild Shape: Panther)

**야생 변신: 표범**은 [드루이드](../../classes/druid.md)가 쓸 수 있는 [야생 변신](wild-shape.md) 형상이다.

## 설명

투명한 채로 [배회](prowl.md)할 수 있는 표범의 모습을 취합니다.

표범 형상은 시작 생명력이 45 [생명력](../../core-rules/hit-points.md)이며 드루이드 레벨 2마다 늘어납니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [야생 변신 충전](../other/wild-shape-charge.md)

## 상위 레벨에서

표범 형상의 생명력과 피해는 아래 표와 같이 드루이드 레벨에 따라 늘어난다:

| 드루이드 레벨 | 생명력 | [물기](bite-panther.md) | [덮치기](pounce-panther.md) | [경정맥 타격](jugular-strike.md) |
|---|---|---|---|---|
| 6 | 45 | +1d4 | +1d6 | +1d6 |
| 8 | 54 | +1d6 | +1d8 | +1d8 |
| 10 | 60 | +1d6 | +1d8 | +1d8 |
| 12 | 68 | +1d8 | +1d10 | +1d10 |

## 기술 정보

UID

`Shout_Wildshape_Panther`

주문 플래그

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), UnavailableInDialogs

## 상태: 야생 변신: 표범

**[야생 변신: 표범](../../conditions/wild-shape-panther-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 표범으로 야생 변신한 상태

### 크리처: 표범

| [근력](../../core-rules/abilities/strength.md) **14** (+2) | [민첩](../../core-rules/abilities/dexterity.md) **15** (+2) | [건강](../../core-rules/abilities/constitution.md) **10** |
|---|---|---|
| 생명력 | 생명력 | 45 |
| 방어력 | 방어력 | 14 |

- **[물기](bite-panther.md) (행동)**: 대상을 뭅니다.

- **[야생 변신 해제](dismiss-wild-shape.md)**: 야생 변신을 해제하고 원래 모습으로 돌아갑니다.

- **[강화 도약](enhanced-jump.md) (추가 행동 + 이동 속도)**: 위, 아래, 건너편으로 도약합니다. [근력](../../core-rules/abilities/strength.md)에 따라 도약할 수 있는 거리가 달라집니다.

- **[경정맥 타격](jugular-strike.md) (행동)**: 크리처의 목을 노리고 달려듭니다. 대상이 [넘어짐](../../conditions/prone.md) 상태라면 추가로 2d6 + 근력 또는 민첩 수정치 [관통](../../core-rules/damage-types/piercing.md) 피해를 줍니다.

- **[달빛 치유](lunar-mend.md) (추가 행동 + 1레벨 주문 슬롯)**: 야생 변신한 동안 [주문 슬롯](../../spells/spells.md)을 소모해 [생명력](../../core-rules/hit-points.md)을 회복합니다. 주문 슬롯 레벨당 1d8 [생명력](../../core-rules/hit-points.md)을 회복합니다.

- **[덮치기](pounce-panther.md) (행동 + 이동 속도)**: 대상에게 뛰어들어 물고, [넘어짐](../../conditions/prone.md) 상태로 만들 수 있습니다. (재충전: 턴마다.)

- **[배회](prowl.md) (행동)**: 먹잇감을 쫓는 동안 [투명](../../conditions/invisible.md) 상태가 됩니다. 투명 상태인 동안 첫 공격이 추가로 1d8 피해를 줍니다. (재충전: [짧은 휴식](../../core-rules/resting.md).)

## 습득 방법

클래스:

- 클래스 레벨 6: [드루이드](../../classes/druid.md)

이 주문은 다음 주문의 변형이다:<br>[야생 변신](wild-shape.md)
