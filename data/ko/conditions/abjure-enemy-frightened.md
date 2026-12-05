---
id: abjure-enemy-frightened
title_en: 'Abjure Enemy: Frightened'
title_ko: '적 배척: 공포'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Abjure_Enemy:_Frightened
source_revision: 441957
source_lastmod: '2026-11-28T13:55:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- ABJURE_ENEMY_FRIGHT
- FRIGHTENED
---

# 적 배척: 공포 (Abjure Enemy: Frightened)

**적 배척: 공포**

- 영향을 받은 크리처는 이동할 수 없다. 공포 상태인 크리처는 [능력 판정](../core-rules/abilities.md)과 [명중 굴림](../core-rules/attacks.md)에도 [불리점](../core-rules/advantage.md)을 받는다.

[공포](technical/frightened-status-group.md)

## 기술 정보

UID

`ABJURE_ENEMY_FRIGHT`

[중첩 ID](../core-rules/conditions.md): `FRIGHTENED`

[상태 그룹](../core-rules/status-groups.md): [SG_Frightened](technical/frightened-status-group.md), [SG_Condition](technical/sg-condition.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[중첩 우선순위](../core-rules/conditions.md): 1

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md), [TickingWithSource](technical/status-properties-tickingwithsource.md)

## 적 배척: 공포의 출처

- [적 배척](../features/actions/abjure-enemy.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `FRIGHTENED`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 적 배척: 공포 | • 영향을 받은 크리처는 이동할 수 없다. 공포 상태인 크리처는 [능력 판정](../core-rules/abilities.md)과 [명중 굴림](../core-rules/attacks.md)에도 [불리점](../core-rules/advantage.md)을 받는다. |
| [공포](frightened-mortal-reminder.md) | • 이동할 수 없다. 공포 상태인 개체는 [능력 판정](../core-rules/abilities.md)과 [명중 굴림](../core-rules/attacks.md)에도 [불리점](../core-rules/advantage.md)을 받는다. |
| [공포](frightened.md) | • 이동할 수 없다. 공포 상태인 개체는 [능력 판정](../core-rules/abilities.md)과 [명중 굴림](../core-rules/attacks.md)에도 [불리점](../core-rules/advantage.md)을 받는다. |
