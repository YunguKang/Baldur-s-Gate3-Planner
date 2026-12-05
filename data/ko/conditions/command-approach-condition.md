---
id: command-approach-condition
title_en: 'Command: Approach (condition)'
title_ko: '명령: 접근 (상태)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Command:_Approach_(condition)
source_revision: 446391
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
- COMMAND_APPROACH
- COMMAND
---

# 명령: 접근 (상태) (Command: Approach (condition))

**명령: 접근**

- 가능한 가장 짧은 경로로 주문시전자를 향해 이동해야 한다.
- [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 할 수 없다.

## 기술 정보

UID

`COMMAND_APPROACH`

[중첩 ID](../core-rules/conditions.md): `COMMAND`

[상태 그룹](../core-rules/status-groups.md): [SG_Approaching](technical/sg-approaching.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[중첩 우선순위](../core-rules/conditions.md): 0

[추가 속성](../core-rules/conditions.md): [LoseControl](technical/status-properties-losecontrol.md)

## 비고

- 영향받은 파티원은 게임의 AI가 완전히 조종하며, AI는 예상치 못한 방식으로 행동할 수 있다.

## 명령: 접근의 출처

- [명령: 접근](../spells/level-1/command-approach.md)
- [명령: 접근](../spells/level-1/command-approach-undead.md)
- [위엄의 망토: 접근](../features/actions/mantle-of-majesty-approach.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `COMMAND`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 명령: 접근 | • 가능한 가장 짧은 경로로 주문시전자를 향해 이동해야 한다.<br>• [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 할 수 없다. |
| [명령: 정지](command-halt-condition.md) | • 이동할 수 없다.<br>• [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 할 수 없다. |
