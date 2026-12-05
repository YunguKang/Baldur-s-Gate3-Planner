---
id: command-grovel-condition
title_en: 'Command: Grovel (condition)'
title_ko: '명령: 엎드리기 (상태)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Command:_Grovel_(condition)
source_revision: 446393
source_lastmod: '2026-11-28T13:54:08Z'
retrieved: '2026-12-02'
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
- COMMAND_GROVEL
---

# 명령: 엎드리기 (상태) (Command: Grovel (condition))

**명령: 엎드리기**

- 이동할 수 없고 [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 사용할 수 없으며, [근력](../core-rules/abilities/strength.md) 및 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.
- 엎드린 크리처에 대한 공격은 그 크리처로부터 3 m (10 ft) 내에서 이루어지면 [이점](../core-rules/advantage.md)을 받는다.

[넘어짐](technical/prone-status-group.md), [의식 불명](technical/unconscious-status-group.md)

## 기술 정보

UID

`COMMAND_GROVEL`

[상태 그룹](../core-rules/status-groups.md): [SG_Prone](technical/prone-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Unconscious](technical/unconscious-status-group.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## 비고

- [넘어짐](prone.md)과 달리, **명령: 엎드리기**에 걸린 크리처는 이동 속도의 절반을 써서 일어설 수 없다. 자신의 턴 종료 시 상태 효과가 끝날 때까지 완전히 무력화된다.

## 명령: 엎드리기의 출처

- [명령: 엎드리기](../spells/level-1/command-grovel.md)
- [명령: 엎드리기 (언데드)](../spells/level-1/command-grovel-undead.md)
- [위엄의 망토: 엎드리기](../features/actions/mantle-of-majesty-grovel.md)
- [사이오닉 암시: 엎드리기](../spells/level-1/psionic-suggestion-grovel.md)
- [사이오닉 암시: 정지](../spells/level-1/psionic-suggestion-halt.md)
