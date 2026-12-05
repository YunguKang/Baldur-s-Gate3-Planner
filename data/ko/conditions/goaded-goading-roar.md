---
id: goaded-goading-roar
title_en: Goaded (Goading Roar)
title_ko: 도발당함 (도발의 포효)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Goaded_(Goading_Roar)
source_revision: 446800
source_lastmod: '2026-11-28T13:54:16Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Bugs
- Conditions
uids:
- TAUNTED
---

# 도발당함 (도발의 포효) (Goaded (Goading Roar))

> "도발당함"은 이 문서로 연결된다. 도발 공격 행동이 사용하는 버전은 [도발당함 (도발 공격)](goaded-goading-attack.md) 문서를 참고.

**도발당함**

- 가능하면 도발한 크리처를 공격해야 한다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `TAUNTED`

[상태 그룹](../core-rules/status-groups.md): [SG_Taunted](technical/sg-taunted.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [LoseControl](technical/status-properties-losecontrol.md), [LoseControlFriendly](technical/status-properties-losecontrolfriendly.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 영향받은 파티원은 게임의 AI가 완전히 조종하며, AI는 예상치 못한 방식으로 행동할 수 있다.
- 도발당함은 이를 건 크리처가 죽어도 해제되지 않는다. 도발당한 파티원은 상태가 자연히 끝날 때까지 AI의 조종을 받는다.

## 버그

- 도발당한 적이 시전자를 공격한다고 되어 있지만, 적의 AI는 전혀 바뀌지 않으며, 도발한 크리처가 공격 범위를 벗어나면 그 크리처를 우선 공격하지 않을 수 있다.
- 이 상태의 툴팁에는 지혜 내성 굴림이 있다고 나오지만, 턴마다 하는 그런 내성 굴림은 존재하지 않는다.

## 도발당함의 출처

- [도발의 폭발](../features/actions/goading-blast.md)
- [도발의 포효](../features/actions/goading-roar.md)
