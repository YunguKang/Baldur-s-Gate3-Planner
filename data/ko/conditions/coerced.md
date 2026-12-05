---
id: coerced
title_en: Coerced
title_ko: 강요당함
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Coerced
source_revision: 446386
source_lastmod: '2026-11-28T13:55:55Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- Has status groups
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- UND_NERE_COERCION
- DOWNED
---

# 강요당함 (Coerced)

**강요당함**

- 네레를 위해 싸우도록 강요당하며 턴마다 1d6 [정신](../core-rules/damage-types/psychic.md) 피해를 받는다.
- 정신 피해가 아닌 피해를 받으면 끝난다.

[매혹](technical/charmed-status-group.md)

## 기술 정보

UID

`UND_NERE_COERCION`

[중첩 ID](../core-rules/conditions.md): `DOWNED`

[상태 그룹](../core-rules/status-groups.md): [SG_Charmed](https://bg3.wiki/wiki/SG_Charmed)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[중첩 우선순위](../core-rules/conditions.md): 0

[추가 속성](../core-rules/conditions.md): [ForceOverhead](technical/status-properties-forceoverhead.md), [LoseControl](technical/status-properties-losecontrol.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 영향받은 파티원은 게임의 AI가 완전히 조종하며, 예상치 못한 방식으로 행동할 수 있다.

## 강요당함의 출처

- [사악한 강압](../spells/level-2/wicked-coercion.md)

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `DOWNED`인 상태는 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 강요당함 | • 네레를 위해 싸우도록 강요당하며 턴마다 1d6 [정신](../core-rules/damage-types/psychic.md) 피해를 받는다.<br>• 정신 피해가 아닌 피해를 받으면 끝난다. |
| [쓰러짐](downed.md) | • 생명력이 0이 되면 의식 불명에 빠지고 [죽음 내성 굴림](../core-rules/death-saving-throw.md)을 해야 한다. 3번 성공하면 출혈이 멈추고 안정 상태가 된다. 3번 실패하면 [사망](dead.md)한다.<br>• 의식 불명인 동안 받는 피해는 모두 실패 1회로 계산된다.<br>• [생명력](../core-rules/hit-points.md)을 회복하면 상태가 제거된다. 아군이 [돕기](../features/actions/help.md)를 사용하면 생명력을 1 회복한다. |
