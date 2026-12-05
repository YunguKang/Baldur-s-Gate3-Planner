---
id: wild-shape-owlbear
title_en: 'Wild Shape: Owlbear'
title_ko: '야생 변신: 아울베어'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Owlbear
source_revision: 430888
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Wild Shape actions
- Bugs
uids:
- Shout_WildShape_Owlbear
properties:
  Cost: Action + Wild Shape Charge
---

# 야생 변신: 아울베어 (Wild Shape: Owlbear)

**야생 변신: 아울베어**는 [드루이드](../../classes/druid.md)가 쓸 수 있는 [야생 변신](wild-shape.md) 형태다.

## 설명

땅을 [파열](rupture.md)시키고 [격분](enrage.md)할 수 있는 **아울베어**의 형상을 취합니다.

아울베어 형태의 시작 [생명력](../../core-rules/hit-points.md)은 65이며 드루이드 레벨 2마다 증가합니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [야생 변신 충전](../other/wild-shape-charge.md)

## 상위 레벨에서

아울베어 형태의 생명력과 피해는 아래 표와 같이 드루이드 레벨에 따라 증가한다:

| 드루이드 레벨 | 생명력 | [발톱](claws-owlbear.md) | [짓누르는 비행](crushing-flight-owlbear-wild-shape.md) | [파열](rupture.md) |
|---|---|---|---|---|
| 6 | 65 | +1d4 | +1d4 | +1d4 |
| 8 | 78 | +1d6 | +1d6 | +1d6 |
| 10 | 94 | +1d6 | +1d6 | +1d6 |
| 12 | 112 | +1d8 | +1d8 | +1d8 |

## 기술 정보

UID

`Shout_WildShape_Owlbear`

주문 플래그

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), UnavailableInDialogs

## 상태: 야생 변신: 아울베어

**[야생 변신: 아울베어](../../conditions/wild-shape-owlbear-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md)까지

- 아울베어로 야생 변신함

### 크리처: 아울베어 (야생 변신)

| [근력](../../core-rules/abilities/strength.md) **20** (+5) | [민첩](../../core-rules/abilities/dexterity.md) **12** (+1) | [건강](../../core-rules/abilities/constitution.md) **17** (+3) |
|---|---|---|
| 생명력 | 생명력 | 65 |
| 방어력 | 방어력 | 15 |
| 이동 속도 | 이동 속도 | 12 m (40 ft) |
| 크기 | 크기 | 대형 |

- **[발톱](claws-owlbear.md) (행동)**: 치명적인 발톱을 휘둘러 대상을 1.5 m (5 ft) 밀어냅니다.

- **[짓누르는 비행](crushing-flight-owlbear-wild-shape.md) (추가 행동 + 이동 속도)**: 대상에게 뛰어들어 물고 [넘어짐](../../conditions/prone.md) 상태로 만듭니다.

- **[야생 변신 해제](dismiss-wild-shape.md)**: 야생 변신을 해제하고 원래 모습으로 돌아갑니다.

- **[분노](enrage.md) (추가 행동 + 격노 충전)**: 아울베어의 원초적 본능에 몸을 맡겨 [근력](../../core-rules/abilities/strength.md)과 [건강](../../core-rules/abilities/constitution.md)이 2 증가하고, [임시 생명력](../../core-rules/hit-points.md) 12를 얻으며, 주변 크리처를 [겁에 질림](../../conditions/fearful.md) 상태로 만들 수도 있습니다.

- **[달빛 치유](lunar-mend.md) (추가 행동 + 1레벨 주문 슬롯)**: 야생 변신 중에 [주문 슬롯](../../spells/spells.md)을 소모해 [생명력](../../core-rules/hit-points.md)을 회복합니다. 주문 슬롯 레벨당 1d8 [생명력](../../core-rules/hit-points.md)을 회복합니다.

- **[파열](rupture.md) (행동)**: 땅을 파열시켜 파편이 주변 물체와 크리처를 찢고 지나가게 합니다.

## 습득 방법

클래스:

- 클래스 레벨 6: [드루이드](../../classes/druid.md)

이 주문은 다음의 변형이다:<br>[야생 변신](wild-shape.md)

## 비고

- 아울베어는 [분노](enrage.md)에 쓸 [격노 충전](../other/rage-charge.md) 3개를 얻는다.*[참고: 버그]*
- 아울베어는 수동 경로 이동(즉, 주 캐릭터를 따라갈 때)을 포함해 기본적으로 [짓누르는 비행](crushing-flight-owlbear-wild-shape.md)으로 도약한다. 이 때문에 근처 NPC가 뜻하지 않게 피해를 입어 적대적으로 변할 수 있다. 따라서 마을에서는 주민 전체를 실수로 도발하지 않도록 드루이드 형태로 돌아가 있는 편이 좋다.
- 짓누르는 비행은 [확대](../../conditions/enlarged.md) 상태에서 높은 곳에서 떨어져 대상을 짓누르는 방식으로 큰 피해를 줄 수 있다. 자세한 설명은 [탑 로프 아울베어 전술](../../creatures/grym.md) 참고.

## 버그

- 플레이어 캐릭터가 컷신이나 대화 때문에 원래 모습으로 돌아가면 아울베어는 [격노 충전](../other/rage-charge.md)을 모두 잃는다.
