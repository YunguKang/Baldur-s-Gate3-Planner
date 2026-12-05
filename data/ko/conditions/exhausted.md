---
id: exhausted
title_en: Exhausted
title_ko: 탈진
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Exhausted
source_revision: 446673
source_lastmod: '2026-11-28T13:54:41Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Conditions with shared stack IDs
- Conditions
uids:
- EXHAUSTED
- EXHAUSTED
---

# 탈진 (Exhausted)

**탈진**

휴식 부족으로 탈진했다. 탈진에는 여섯 단계가 있으며, 단계가 오를수록 더 나빠진다. [긴 휴식](../core-rules/resting.md)을 마치면 탈진 단계가 1 감소한다.

## 기술 정보

UID

`EXHAUSTED`

[중첩 ID](../core-rules/conditions.md): `EXHAUSTED`

[상태 그룹](../core-rules/status-groups.md): [SG_Exhausted](technical/sg-exhausted.md), [SG_Condition](technical/sg-condition.md)

## 탈진의 출처

- [다친 새](../creatures/wounded-bird.md)는 치유받은 뒤 이 상태를 얻는다.
- [바실리스크 관문 병영](../locations/basilisk-gate-barracks.md) 앞의 훈련병들은 훈련용 허수아비를 공격하면서 일시적으로 탈진 상태가 된다.

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `EXHAUSTED`인 상태는 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 탈진 | 휴식 부족으로 탈진했다. 탈진에는 여섯 단계가 있으며, 단계가 오를수록 더 나빠진다. [긴 휴식](../core-rules/resting.md)을 마치면 탈진 단계가 1 감소한다. |
| [갓 태어남](newborn.md) | • [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md).<br>• [방어력](../core-rules/armour-class.md) 5 감소.<br>• [생명력](../core-rules/hit-points.md) 10 감소.<br>• [반응](../core-rules/resources.md)을 사용할 수 없다. |
| [기진맥진](worn-out.md) | 완전히 기진맥진한 느낌이다. 그냥 하루가 길었던 탓일 수도 있다... |
