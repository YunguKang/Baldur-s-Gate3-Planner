---
id: grappled
title_en: Grappled
title_ko: 붙잡힘
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Grappled
source_revision: 444603
source_lastmod: '2026-11-28T13:57:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Conditions without sources
- Unobtainable
- Has status groups
- Has status properties
- Bugs
- Conditions
uids:
- GRAPPLED
---

# 붙잡힘 (Grappled)

|  | 이 문서는 패치 8 기준으로 **일반적인 게임 플레이에는 등장하지 않지만** 서드파티 도구로는 접근할 수 있는 콘텐츠(캐릭터, 퀘스트, 아이템, 메커니즘 등)를 다룬다. |
|---|---|

> 이 문서는 구현되지 않은 붙잡힘 상태를 다룬다. 다른 뜻은 [붙잡기 (동음이의)](../disambiguation/grapple-disambiguation.md)를 참고.

**붙잡힘**

- 영향받은 개체는 [행동 불능](technical/incapacitated-status-group.md) 상태이며, 붙잡혀 있는 동안에는 피해를 받지 않는다. [돕기](../features/actions/help.md)로 풀어 주자!

[행동 불능](technical/incapacitated-status-group.md)

## 기술 정보

UID

`GRAPPLED`

[상태 그룹](../core-rules/status-groups.md): [SG_Incapacitated](technical/incapacitated-status-group.md), [SG_Condition](technical/sg-condition.md)

[추가 속성](../core-rules/conditions.md): [OverheadOnTurn](technical/status-properties-overheadonturn.md), [TickingWithSource](technical/status-properties-tickingwithsource.md)

## 버그

이 상태는 `Target_Help`의 대상이 아니므로 실제로는 돕기 행동으로 제거할 수 없다.[*확인 필요*]
