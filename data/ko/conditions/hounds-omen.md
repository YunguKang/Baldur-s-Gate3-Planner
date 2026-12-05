---
id: hounds-omen
title_en: Hound's Omen
title_ko: 사냥개의 징조
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Hound's_Omen
source_revision: 443754
source_lastmod: '2026-11-28T13:56:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Conditions without sources
- Legacy condition section
- Conditions
- Patch 8 content
uids:
- OMEN_TECHNICAL
---

# 사냥개의 징조 (Hound's Omen)

**사냥개의 징조**

- [산성](../core-rules/damage-types/acid.md), [냉기](../core-rules/damage-types/cold.md), [화염](../core-rules/damage-types/fire.md), [번개](../core-rules/damage-types/lightning.md), [독](../core-rules/damage-types/poison.md), [천둥](../core-rules/damage-types/thunder.md) 중 하나가 될 수 있는 어두운 징조이다.
- 영향받은 개체가 해당 유형의 피해를 받으면 사냥개의 주인이 [마술 점수](../core-rules/sorcery-point.md) 1을 회복한다.

## 기술 정보

UID

`OMEN_TECHNICAL`

## 징조 굴림과 작동 방식

발더스 게이트 3의 패치 8 업데이트는 새로 만들어진 `OMEN_ROLL` 상태가 원소 효과를 적용하는 방식을 처리하는 새 스크립트 `OmenRolling()`을 도입했다. 이 스크립트가 발동되면 게임은 먼저 대상이 `OMEN_ACID` 같은 특정 징조에 이미 걸려 있는지 확인한다. 걸려 있지 않으면 보조 함수 `RollDieAgainstPercent()`를 호출한다. 이 함수는 예전 코드(`RollDieAgainstDC()`)를 바탕으로 만들어진 것으로 보이며, 형식상 난이도 매개변수를 포함하고 있지만 이를 완전히 무시한다. 대신 이 스크립트는 단순히 주사위를 굴린 뒤 그 수를 둘로 나누어 나머지가 있는지 살펴 결과가 짝수인지 홀수인지 확인한다.

이 특이점 때문에 계산 전체가 단순한 50/50 동전 던지기가 된다. 게임은 이 상태들을 동시에 굴리지 않고 엄격한 순서대로 굴리기 때문에, 이 메커니즘은 크게 치우친 분포를 만든다. 산성이 가장 먼저 판정되어 온전한 50% 적용률을 유지한다. 반대로 천둥이나 독처럼 목록 맨 끝에 있는 상태는 앞선 네 번의 판정(산성, 냉기, 화염, 번개)이 모두 실패해야만 발동하므로, 적용될 확률이 3.125%에 불과하다.

### 버그가 있는 불길한 물기

| 상태 | 적용 확률 | 누적 확률 |
|---|---|---|
| [산성의 징조](omen-of-acid.md) | 50% | 50% |
| [냉기의 징조](omen-of-cold.md) | 50% | 25% |
| [화염의 징조](omen-of-fire.md) | 50% | 12.5% |
| [번개의 징조](omen-of-lightning.md) | 50% | 6.25% |
| [천둥의 징조](omen-of-thunder.md) | 50% | 3.125% |
| [독의 징조](omen-of-poison.md) | 100% | 3.125% |

### 의도된 불길한 물기

| 상태 | 적용 확률 | 누적 확률 |
|---|---|---|
| [산성의 징조](omen-of-acid.md) | 16.7% | 16.7% |
| [냉기의 징조](omen-of-cold.md) | 20% | 16.7% |
| [화염의 징조](omen-of-fire.md) | 25% | 16.7% |
| [번개의 징조](omen-of-lightning.md) | 33% | 16.7% |
| [천둥의 징조](omen-of-thunder.md) | 50% | 16.7% |
| [독의 징조](omen-of-poison.md) | 100% | 16.7% |
