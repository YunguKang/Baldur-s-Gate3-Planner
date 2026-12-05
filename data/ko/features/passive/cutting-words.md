---
id: cutting-words
title_en: Cutting Words
title_ko: 신랄한 말
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Cutting_Words
source_revision: 432220
source_lastmod: '2026-11-28T13:26:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Passives that gain benefits at higher levels
- Bugs
- Class features
- Passive features
uids:
- CuttingWords
- Interrupt_CuttingWords
---

# 신랄한 말 (Cutting Words)

**신랄한 말**은 [전승 학파](../../classes/subclasses/college-of-lore.md) 바드가 쓸 수 있는 지속 효과 특성/반응으로, 명중 굴림, 내성 굴림, 능력 판정에 페널티 주사위를 적용하는 반응을 부여한다.

## 설명

재치로 크리처의 주의를 흩뜨리고 자신감을 꺾습니다.

## 상위 레벨에서

- 바드 레벨 5에서 페널티가 -1d8로 늘어난다.
- 바드 레벨 10에서 페널티가 -1d10으로 늘어난다.

## 기술 정보

UID

`CuttingWords`

속성 플래그: Highlighted

## 반응: 신랄한 말

신랄한 말 (반응 + 바드의 고양감)

대상은 [명중 굴림](../../core-rules/attacks.md), [능력 판정](../../core-rules/abilities.md) 또는 주는 피해에 -1d6 페널티를 받습니다.

- 묻기
- UID `Interrupt_CuttingWords`

## 습득 방법

클래스:

- 클래스 레벨 3: [전승 학파](../../classes/subclasses/college-of-lore.md)

## 비고

- D&D 5판 규칙과 달리 신랄한 말은 피해 굴림에 적용할 수 없다. 대신 내성 굴림에 적용할 수 있다(원래는 웅변 학파 바드만 쓸 수 있는 기능이다).
- 대부분의 경우 이 행동을 쓰면 시전자가 말로 빈정거리거나 대상을 모욕하는데, 이때 [악랄한 조롱](../../spells/level-0/vicious-mockery.md)과 같은 대사 목록에서 대사를 가져온다. [이 대사들](../../lists/list-of-vicious-mockery-insults.md)은 평소 이 행동을 쓸 수 없는 캐릭터의 것까지 모두 음성으로 녹음되어 있다.

## 버그

- 시각 효과와 반응 주문은 공격에 명중 굴림이 있든 내성 굴림이 있든 항상 공격의 *출처*를 향한다. 그 결과 적이 아닌 크리처가 시전한 주문에 대한 적의 내성 굴림을 낮추려고 신랄한 말을 써도 시각 효과와 반응 주문은 여전히 그 시전자를 향한다.
  - 반응 주문은 해로운 주문으로 표시되어 있어, 시전자가 중립 크리처라면 바드와 그 파티에게 적대적으로 변할 수 있다.
- 반응 처리 과정의 버그 때문에, 신랄한 말로 적이 내성 굴림에 실패하게 되면 요구 조건이 여러 개인 일부 능력에서 그 요구 조건이 무시된다. [관통 사격](../actions/piercing-shot.md), [불경한 징벌](../actions/profane-scourge.md), [학살](../actions/slay.md)에서 이런 현상이 확인되었다.
- `HasVerbalComponent` 플래그가 붙어 있는데도 신랄한 말은 침묵 상태에서도 쓸 수 있다.
- 신랄한 말은 전투 기록에 표시될 때 설명에 바드 주사위의 크기를 보여 주지 않는다.
- 신랄한 말은 신랄한 말을 쓰는 바드(*관찰자*)가 아니라 공격의 *출처*의 바드 레벨을 확인한다. 그 결과 공격자도 바드가 아닌 한, 신랄한 말이 발동할 수 있는 굴림 값의 최대 차이는 레벨 5 이상인 바드에게 기대되는 8이나 10이 아니라 6이다.
