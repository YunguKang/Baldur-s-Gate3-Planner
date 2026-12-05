---
id: goaded-goading-attack
title_en: Goaded (Goading Attack)
title_ko: 도발당함 (도발 공격)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Goaded_(Goading_Attack)
source_revision: 446790
source_lastmod: '2026-11-28T13:57:18Z'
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
- GOADING_ATTACK
---

# 도발당함 (도발 공격) (Goaded (Goading Attack))

**도발당함**

- 주문시전자가 아닌 대상을 상대로 한 명중 굴림에 [불리점](../core-rules/advantage.md)을 받는다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `GOADING_ATTACK`

[상태 그룹](../core-rules/status-groups.md): [SG_Taunted](technical/sg-taunted.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [LoseControl](technical/status-properties-losecontrol.md), [LoseControlFriendly](technical/status-properties-losecontrolfriendly.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 영향받은 파티원은 게임의 AI가 완전히 조종하며, AI는 예상치 못한 방식으로 행동할 수 있다.
- 도발당함은 이 상태를 건 크리처가 죽어도 해제되지 않는다. 도발당한 파티원은 상태가 자연히 끝날 때까지 AI의 조종을 받는다.

## 버그

- 도발당한 적이 시전자를 공격한다고 적혀 있지만, 적의 AI는 전혀 바뀌지 않으며, 도발한 크리처가 공격 범위를 벗어나면 그 크리처를 우선해 공격하지 않을 수 있다.
- 이 상태의 툴팁에는 지혜 내성 굴림이 있다고 적혀 있지만, 턴마다 하는 그런 내성 굴림은 존재하지 않는다.
- 이 상태의 영향을 받는 캐릭터는 상태를 건 쪽을 상대로 할 때도 포함해 *모든* 명중 굴림에 불리점을 받는다.

## 도발당함의 출처

- [도발 공격 (근접)](../features/actions/goading-attack-melee.md)
- [도발 공격 (원거리)](../features/actions/goading-attack-ranged.md)
