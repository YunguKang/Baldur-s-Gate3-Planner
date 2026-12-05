---
id: expert-divination
title_en: Expert Divination
title_ko: 숙련된 예지술
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Expert_Divination
source_revision: 432532
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- ExpertDivination
---

# 숙련된 예지술 (Expert Divination)

**숙련된 예지술**은 [예지술 학파](../../classes/subclasses/divination-school.md) 위저드의 지속 효과 특성으로, 예지 주사위를 하나 더 부여하고, 사용자가 예언을 달성해 소모한 예지 주사위를 짧은 휴식마다 되찾을 수 있게 한다. 예언은 대개 특정 학파의 주문을 시전하거나 특정 유형의 피해를 주는 것이다.

## 설명

[예지 주사위](portent.md)를 하나 더 얻습니다. [짧은 휴식](../../core-rules/resting.md)을 하면 [예언](../other/prophecy.md)을 받습니다. 예언을 달성하면 잃은 예지 주사위를 되찾습니다.

## 기술 정보

UID

`ExpertDivination`

속성 플래그: Highlighted

## 습득 방법

클래스:

- 클래스 레벨 6: [예지술 학파](../../classes/subclasses/divination-school.md)

## 비고

- 이 특성은 위저드의 예지 주사위 최대 개수를 3으로 늘린다.*[참고: 버그]*
- 짧은 휴식 후 사용자는 소모한 예지 주사위마다 무작위 예언을 하나씩 받는다. 이 예언을 달성하면 주사위 하나가 새로운 무작위 값으로 회복된다.*[참고: 버그]*
- 종합하면 숙련된 예지술은 위저드가 쓸 수 있는 예지 주사위 수를 긴 휴식마다 2개에서 짧은 휴식마다 최대 3개로 늘린다.
- 나올 수 있는 예언은 다음과 같다:
  - 특정 피해 유형으로 피해 주기:
    - [예언: 읽은 뒤 태울 것](../../conditions/prophecy-burn-after-reading.md)
    - [예언: 싸늘한 대접](../../conditions/prophecy-frosty-reception.md)
    - [예언: 충격적인 계시](../../conditions/prophecy-shocking-revelation.md)
    - [예언: 우레 같은 박수](../../conditions/prophecy-thunderous-applause.md)
    - [예언: 강압적인 고집](../../conditions/prophecy-forceful-insistence.md)
    - [예언: 무덤의 운명](../../conditions/prophecy-grave-fate.md)
    - [예언: 독기 어린 말](../../conditions/prophecy-venomous-words.md)
    - [예언: 두통](../../conditions/prophecy-headache.md)
    - [예언: 거룩한 깨달음](../../conditions/prophecy-holy-epiphany.md)
    - [예언: 용광로](../../conditions/prophecy-melting-pot.md)
    - [예언: 무딘 도구](../../conditions/prophecy-a-blunt-tool.md)
    - [예언: 살짝 찌르기](../../conditions/prophecy-a-little-prick.md)
    - [예언: 날카로운 칼날](../../conditions/prophecy-cutting-edge.md)
  - 특정 [학파](https://bg3.wiki/wiki/School)의 주문 시전하기:
    - [예언: 수호](../../conditions/prophecy-guarded.md)
    - [예언: 작은 도움](../../conditions/prophecy-a-little-help.md)
    - [예언: 예측 가능](../../conditions/prophecy-predictable.md)
    - [예언: 주문 속박](../../conditions/prophecy-spellbinding.md)
    - [예언: 방출](../../conditions/prophecy-evocative.md)
    - [예언: 놀란 척](../../conditions/prophecy-feign-surprise.md)
    - [예언: 죽도록 옳음](../../conditions/prophecy-dead-right.md)
    - [예언: 변화](../../conditions/prophecy-changes.md)
  - [예언: 박식함](../../conditions/prophecy-well-read.md): [두루마리](../../disambiguation/scroll.md)로 주문을 배우거나 시전한다.
  - [예언: 자선 베풀기](../../conditions/prophecy-delivering-alms.md): 아군을 [돕기](../actions/help.md)로 돕는다.*[참고: 버그]*
  - [예언: 보상 수확](../../conditions/prophecy-reap-rewards.md): 적을 죽인다.

## 버그

- [예언: 자선 베풀기](../../conditions/prophecy-delivering-alms.md)는 게임 코드에 존재하지 않는 지속 효과를 참조하기 때문에 달성할 수 없다.
- 예지술 위저드는 값마다 주사위를 하나씩만 가질 수 있는데, 게임은 긴 휴식 후 부여되는 예지 주사위에 대해서만 값이 겹치지 않도록 보장한다. 따라서 위저드가 이미 같은 값의 주사위를 갖고 있으면 예언을 달성해도 추가 주사위를 얻지 못할 수 있다. 예를 들어 예지 주사위가 2개 남은 위저드는 10% 확률로, 1개 남은 위저드는 5% 확률로 새 주사위를 얻지 못한다.
- 턴제 모드가 아닐 때 효과 범위 주문을 시전하면, 특정 피해 유형을 주어 발동하는 예언이 여러 번 발동해 새 예지 주사위를 여러 개 얻을 수 있으며, 3개 한도를 넘는 일도 흔하다. 예를 들어 예지술 위저드가 [예언: 읽은 뒤 태울 것](../../conditions/prophecy-burn-after-reading.md)과 [예언: 충격적인 계시](../../conditions/prophecy-shocking-revelation.md)를 모두 가진 채 전투 밖에서 [번개 충전](../../conditions/lightning-charges.md)이 있는 상태로 적 다섯 명 무리에게 [화염구](../../spells/level-3/fireball.md)를 시전하면, 두 예언이 적마다 한 번씩 발동해 새 예지 주사위를 최대 10개 얻는다.
