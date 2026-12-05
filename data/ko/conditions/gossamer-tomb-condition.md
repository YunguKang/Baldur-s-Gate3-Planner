---
id: gossamer-tomb-condition
title_en: Gossamer Tomb (condition)
title_ko: 거미줄 무덤 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Gossamer_Tomb_(condition)
source_revision: 446801
source_lastmod: '2026-11-28T13:55:59Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Honour mode
- Has status groups
- Bugs
- Conditions
uids:
- FOR_SPIDERQUEEN_SILKTOMB
- FOR_SPIDERQUEEN_SILKTOMB_ANIMAL_LARGE
- FOR_SPIDERQUEEN_SILKTOMB_ANIMAL_MEDIUM
- FOR_SPIDERQUEEN_SILKTOMB_ANIMAL_SMALL
- FOR_SPIDERQUEEN_SILKTOMB_HUMANOID_LARGE
- FOR_SPIDERQUEEN_SILKTOMB_HUMANOID_SMALL
- FOR_SPIDERQUEEN_SILKTOMB
---

# 거미줄 무덤 (상태) (Gossamer Tomb (condition))

이 문서는 [명예 모드](../core-rules/difficulty.md) 전용 콘텐츠를 다룬다.

**거미줄 무덤**

- 이 크리처는 [기생충 감염](infested-ettercap.md)된 거미줄에 파묻혀 이동하거나 행동을 할 수 없다. [산성](../core-rules/damage-types/acid.md) 또는 [화염](../core-rules/damage-types/fire.md) 피해로 거미줄을 제거하지 않으면 거미줄이 폭발해 파묻힌 크리처에게 10d8 [독](../core-rules/damage-types/poison.md)*[참고: 버그]* 피해를 입힌다.

[행동 불능](technical/incapacitated-status-group.md)

## 기술 정보

UIDs

`FOR_SPIDERQUEEN_SILKTOMB`

`FOR_SPIDERQUEEN_SILKTOMB_ANIMAL_LARGE`

`FOR_SPIDERQUEEN_SILKTOMB_ANIMAL_MEDIUM`

`FOR_SPIDERQUEEN_SILKTOMB_ANIMAL_SMALL`

`FOR_SPIDERQUEEN_SILKTOMB_HUMANOID_LARGE`

`FOR_SPIDERQUEEN_SILKTOMB_HUMANOID_SMALL`

[중첩 ID](../core-rules/conditions.md): `FOR_SPIDERQUEEN_SILKTOMB`

[상태 그룹](../core-rules/status-groups.md): [SG_Incapacitated](technical/incapacitated-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Paralyzed](technical/paralyzed-status-group.md)

## 버그

- 오타 때문에 이 상태는 실제로 8d10 [독](../core-rules/damage-types/poison.md)이 아니라 10d8 [독](../core-rules/damage-types/poison.md) 피해를 입힌다.

## 거미줄 무덤의 출처

- [거미줄 무덤](../features/actions/gossamer-tomb.md)
