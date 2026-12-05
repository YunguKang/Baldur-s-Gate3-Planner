---
id: hideous-laughter
title_en: Hideous Laughter
title_ko: 끔찍한 웃음
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Hideous_Laughter
source_revision: 446855
source_lastmod: '2026-11-28T13:54:16Z'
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
- HIDEOUS_LAUGHTER
---

# 끔찍한 웃음 (Hideous Laughter)

**끔찍한 웃음**

- 이동하거나 [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 할 수 없으며, [근력](../core-rules/abilities/strength.md) 및 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처에 대한 공격은 그 크리처로부터 3 m (10 ft) 내에서 하면 [이점](../core-rules/advantage.md)을 받는다.
- 자신의 턴이 끝날 때나 피해를 받을 때, 이 개체는 효과를 떨쳐내려고 시도할 수 있다.

[넘어짐](technical/prone-status-group.md), [의식 불명](technical/unconscious-status-group.md)

## 기술 정보

UID

`HIDEOUS_LAUGHTER`

[상태 그룹](../core-rules/status-groups.md): [SG_Prone](technical/prone-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Unconscious](technical/unconscious-status-group.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## 비고

- 끔찍한 웃음은 [넘어짐](prone.md)을 부모 상태로 사용하므로 다음 상태 그룹을 물려받는다: `SG_Prone, SG_Condition, SG_Unconscious`. [전설적 저항: 행동 불능](legendary-resistance-incapacitation.md)은 `AppliesCrowdControlStatus()` 스크립트를 통해 `SG_Prone`과 `SG_Unconscious`를 확인하므로, 끔찍한 웃음 시전 시도에 올바르게 발동한다.
- 일반적인 넘어짐과 달리, 이 상태는 [돕기](../features/actions/help.md) 행동으로 해제할 수 없다.

## 끔찍한 웃음의 출처

- [타샤의 끔찍한 웃음 두루마리](../items/consumables/scroll-of-tashas-hideous-laughter.md)
- [음산한 아이러니](../features/passive/grim-irony.md)
- [타샤의 끔찍한 웃음](../spells/level-1/tashas-hideous-laughter.md)
