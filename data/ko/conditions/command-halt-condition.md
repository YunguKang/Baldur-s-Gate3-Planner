---
id: command-halt-condition
title_en: 'Command: Halt (condition)'
title_ko: '명령: 정지 (상태)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Command:_Halt_(condition)
source_revision: 446394
source_lastmod: '2026-11-28T13:54:08Z'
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
- COMMAND_HALT
- COMMAND
---

# 명령: 정지 (상태) (Command: Halt (condition))

**명령: 정지**

- 이동할 수 없다.
- [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 사용할 수 없다.

[행동 불능](technical/incapacitated-status-group.md)

## 기술 정보

UID

`COMMAND_HALT`

[중첩 ID](../core-rules/conditions.md): `COMMAND`

[상태 그룹](../core-rules/status-groups.md): [SG_Incapacitated](technical/incapacitated-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Paralyzed](technical/paralyzed-status-group.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[중첩 우선순위](../core-rules/conditions.md): 4

[추가 속성](../core-rules/conditions.md): [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 명령: 정지의 출처

- [명령: 정지](../spells/level-1/command-halt.md)
- [명령: 정지](../spells/level-1/command-halt-undead.md)
- [위엄의 망토: 정지](../features/actions/mantle-of-majesty-halt.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `COMMAND`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [명령: 접근](command-approach-condition.md) | • 가능한 가장 짧은 경로로 주문시전자를 향해 이동해야 한다.<br>• [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 사용할 수 없다. |
| 명령: 정지 | • 이동할 수 없다.<br>• [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 사용할 수 없다. |
