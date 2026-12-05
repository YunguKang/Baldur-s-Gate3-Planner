---
id: frightened-mortal-reminder
title_en: Frightened (Mortal Reminder)
title_ko: 공포 (필멸의 경고)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Frightened_(Mortal_Reminder)
source_revision: 443533
source_lastmod: '2026-11-28T13:57:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- CLARIFIED_MORTALITY
- FRIGHTENED
---

# 공포 (필멸의 경고) (Frightened (Mortal Reminder))

> 참고: [공포](frightened.md)

**공포**

- 이동할 수 없다. 공포 상태인 개체는 [능력 판정](../core-rules/abilities.md)과 [명중 굴림](../core-rules/attacks.md)에도 [불리점](../core-rules/advantage.md)을 받는다.

[공포](technical/frightened-status-group.md)

## 기술 정보

UID

`CLARIFIED_MORTALITY`

[중첩 ID](../core-rules/conditions.md): `FRIGHTENED`

[상태 그룹](../core-rules/status-groups.md): [SG_Frightened](technical/frightened-status-group.md), [SG_Condition](technical/sg-condition.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 이 상태는 [TickingWithSource](technical/status-properties-tickingwithsource.md) 속성이 없다는 점에서 일반 [공포](frightened.md) 상태와 다르다. 따라서 효과를 건 쪽의 턴이 아니라 공포에 걸린 크리처의 턴에 지속 시간이 줄어든다.

## 공포의 출처

- [필멸의 경고](../features/passive/mortal-reminder.md)

## 중첩 ID가 같은 상태

다음은 [중첩 ID가](../core-rules/conditions.md) `FRIGHTENED`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [적 배척: 공포](abjure-enemy-frightened.md) | • 영향받은 크리처는 이동할 수 없다. 공포 상태인 크리처는 [능력 판정](../core-rules/abilities.md)과 [명중 굴림](../core-rules/attacks.md)에도 [불리점](../core-rules/advantage.md)을 받는다. |
| 공포 | • 이동할 수 없다. 공포 상태인 개체는 [능력 판정](../core-rules/abilities.md)과 [명중 굴림](../core-rules/attacks.md)에도 [불리점](../core-rules/advantage.md)을 받는다. |
| [공포](frightened.md) | • 이동할 수 없다. 공포 상태인 개체는 [능력 판정](../core-rules/abilities.md)과 [명중 굴림](../core-rules/attacks.md)에도 [불리점](../core-rules/advantage.md)을 받는다. |
