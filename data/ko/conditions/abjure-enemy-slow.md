---
id: abjure-enemy-slow
title_en: 'Abjure Enemy: Slow'
title_ko: '적 배척: 감속'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Abjure_Enemy:_Slow
source_revision: 441959
source_lastmod: '2026-11-28T13:54:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups
- No tick type
- No stack type
- Has stack priority
- Has status properties
- Bugs
- Conditions
uids:
- ABJURE_ENEMY_SLOW
- ABJURE_ENEMY
---

# 적 배척: 감속 (Abjure Enemy: Slow)

**적 배척: 감속**

- 영향받은 크리처의 [이동 속도](../core-rules/resources.md)가 절반이 된다. 피해를 받으면 이 상태가 끝난다.

## 기술 정보

UID

`ABJURE_ENEMY_SLOW`

[중첩 ID](../core-rules/conditions.md): `ABJURE_ENEMY`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[중첩 우선순위](../core-rules/conditions.md): 0

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## 버그

- 이동 속도가 절반이 되지 않는다. 대신 이동 비용이 1.5배가 된다.
- 이 상태는 캐릭터가 피해를 받을 때가 아니라, 캐릭터를 대상으로 빗나가지 않은 행동이 이루어지면 제거된다.

## 적 배척: 감속의 출처

- [적 배척](../features/actions/abjure-enemy.md)
