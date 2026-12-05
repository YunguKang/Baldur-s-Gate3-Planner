---
id: befuddled-timmask-spores
title_en: Befuddled (Timmask Spores)
title_ko: 혼미 (팀마스크 포자)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Befuddled_(Timmask_Spores)
source_revision: 446248
source_lastmod: '2026-11-28T13:55:37Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions
uids:
- TIMMASK_SPORES
---

# 혼미 (팀마스크 포자) (Befuddled (Timmask Spores))

> 이 문서는 팀마스크 포자가 부여하는 상태를 다룬다. [혼란 광선](../features/actions/confusion-ray.md)이 부여하는 상태는 [혼미 (혼란 광선)](befuddled-confusion-ray.md) 참고.

**혼미**

- 영향을 받은 개체는 자신의 행동을 통제하지 못하고 정처 없이 돌아다닌다.

## 기술 정보

UID

`TIMMASK_SPORES`

[상태 그룹](../core-rules/status-groups.md): [SG_Confused](technical/sg-confused.md), [SG_Condition](technical/sg-condition.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [LoseControl](technical/status-properties-losecontrol.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 영향을 받은 파티원은 게임의 AI가 완전히 조종하며, 예상치 못한 방식으로 행동할 수 있다.
- 이 상태는 [혼미](befuddled-confusion-ray.md)와 이름은 같지만 다른 상태다.

## 혼미의 출처

- [팀마스크 포자](../core-rules/surfaces/timmask-spores-cloud.md)
- [메레곤 물약](../items/consumables/merregon-potion.md)
- [팀마스크 포자 (클래스 행동)](../features/actions/timmask-spores-class-action.md)
