---
id: befuddled-confusion-ray
title_en: Befuddled (Confusion Ray)
title_ko: 혼미 (혼란 광선)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Befuddled_(Confusion_Ray)
source_revision: 446247
source_lastmod: '2026-11-28T13:57:11Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Bugs
- Conditions
uids:
- CONFUSION_RAY
---

# 혼미 (혼란 광선) (Befuddled (Confusion Ray))

> 이 문서는 [혼란 광선](../features/actions/confusion-ray.md)이 적용하는 상태를 다룬다. 팀마스크 포자가 적용하는 상태는 [혼미 (팀마스크 포자)](befuddled-timmask-spores.md) 문서를 참고.

**혼미**

- 영향받은 개체는 자신의 행동을 통제하지 못하고 정처 없이 돌아다닌다.

## 기술 정보

UID

`CONFUSION_RAY`

[상태 그룹](../core-rules/status-groups.md): [SG_Stunned](https://bg3.wiki/wiki/SG_Stunned), [SG_Condition](technical/sg-condition.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 버그

- 이 상태는 [혼미](befuddled-timmask-spores.md) (`TIMMASK_SPORES`)가 아니라 [진정됨](pacified.md) (`PACIFYING_SPORES`)을 상위 상태로 사용한다. 그 결과 영향받은 캐릭터는 혼란에 빠진 것처럼 행동하는 대신 기절한다.

## 혼미의 출처

- [혼란 광선](../features/actions/confusion-ray.md)
