---
id: wild-shape-wolf
title_en: 'Wild Shape: Wolf'
title_ko: "야생 변신: 늑대"
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Wolf
source_revision: 414429
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Wild Shape actions
uids:
- Shout_WildShape_Wolf_Dire
properties:
  Cost: Action + Wild Shape Charge
---

# 야생 변신: 늑대 (Wild Shape: Wolf)

**야생 변신: 늑대**는 [드루이드](../../classes/druid.md)가 쓸 수 있는 [야생 변신](wild-shape.md) 형상이다.

## 설명

아군을 [고무](inciting-howl-wolf.md)하고 적의 [주의를 끌](exposing-bite.md) 수 있는 다이어 울프의 모습을 취합니다. 다이어 울프의 시작 생명력은 [생명력](../../core-rules/hit-points.md) 18이며, 드루이드 레벨이 둘 오를 때마다 늘어납니다.

동물의 모습인 동안에는 말을 하거나 주문을 시전할 수 없습니다. [지능](../../core-rules/abilities/intelligence.md), [지혜](../../core-rules/abilities/wisdom.md), [매력](../../core-rules/abilities/charisma.md) 수치를 제외하고 야수 형상의 능력치를 따릅니다.

야수 형상의 [생명력](../../core-rules/hit-points.md)이 0이 되면 원래 모습으로 돌아갑니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [야생 변신 충전](../other/wild-shape-charge.md)

## 상위 레벨에서

늑대 형상의 생명력과 피해는 아래 표와 같이 드루이드 레벨에 따라 늘어난다.

| 드루이드 레벨 | 생명력 | [물기](bite-dire-wolf.md) | [약점 노출 물기](exposing-bite.md) |
|---|---|---|---|
| 4 | 25 | +1d6 | +1d6 |
| 6 | 35 | +1d6 | +1d6 |
| 8 | 49 | +1d8 | +1d8 |
| 10 | 69 | +1d8 | +1d8 |
| 12 | 97 | +1d10 | +1d10 |

## 기술 정보

UID

`Shout_WildShape_Wolf_Dire`

주문 플래그

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), UnavailableInDialogs

## 상태: 야생 변신: 다이어 울프

**[야생 변신: 다이어 울프](../../conditions/wild-shape-dire-wolf-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 다이어 울프로 야생 변신했습니다

### 크리처: 다이어 울프 (야생 변신)

| [근력](../../core-rules/abilities/strength.md) **17** (+3) | [민첩](../../core-rules/abilities/dexterity.md) **15** (+2) | [건강](../../core-rules/abilities/constitution.md) **15** (+2) |
|---|---|---|
| 생명력 | 생명력 | 18 |
| 방어력 | 방어력 | 14 |

- **[물기](bite-dire-wolf.md) (행동)**: 대상을 뭅니다.

- **[야생 변신 해제](dismiss-wild-shape.md)**: 야생 변신을 해제하고 원래 모습으로 돌아갑니다.

- **[달빛 치유](lunar-mend.md) (추가 행동 + 1레벨 주문 슬롯)**: 야생 변신한 동안 [주문 슬롯](../../spells/spells.md)을 소모해 [생명력](../../core-rules/hit-points.md)을 회복합니다. 주문 슬롯 레벨마다 [생명력](../../core-rules/hit-points.md)을 1d8 회복합니다.

- **[선동의 울부짖음](inciting-howl-wolf.md) (행동)**: 무리를 불러 모읍니다. 소리가 들리는 범위 안의 아군은 각자 다음 턴에 3 m (10 ft) 더 이동할 수 있습니다. (재충전: 전투마다.)

- **[약점 노출 물기](exposing-bite.md) (행동)**: 대상을 살짝 물어 주의를 끕니다. 공격이 명중하면 2 m (7 ft) 이내에서 대상에게 가하는 다음 공격이 [치명타](../../core-rules/critical-hit.md)가 됩니다. (재충전: [짧은 휴식](../../core-rules/resting.md).)

- **[무리 전술](../passive/pack-tactics.md)**: 아군이 대상의 3 m (10 ft) 이내에 있고 [행동 불능](../../conditions/incapacitated-condition.md) 상태가 아니면, 그 대상에 대한 [명중 굴림](../../core-rules/attacks.md)에 [이점](../../core-rules/advantage.md)을 얻습니다.

## 습득 방법

클래스:

- 클래스 레벨 2: [드루이드](../../classes/druid.md)

이 주문은 다음의 변형이다:<br>[야생 변신](wild-shape.md)
