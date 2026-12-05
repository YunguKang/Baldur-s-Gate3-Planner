---
id: blacked-out
title_en: Blacked Out
title_ko: '의식 잃음'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Blacked_Out
source_revision: 446289
source_lastmod: '2026-11-28T13:54:59Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- Condition pages with honour properties
- Has status groups
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- TWN_DISTILLERY_DRUNK_03
- TWN_DISTILLERY_DRUNK_STATUS
---

# 의식 잃음 (Blacked Out)

**의식 잃음**

- 티소볼드가 자기 양조주를 과음했다. [방어력](../core-rules/armour-class.md)에 -5 페널티를 받고 참격, 관통, 타격, 천둥 피해에 [취약](../core-rules/resistances.md)해진다.

[넘어짐](technical/prone-status-group.md), [의식 불명](technical/unconscious-status-group.md)

### 명예 모드

- 티소볼드는 더 이상 참격, 관통, 타격, 천둥 피해에 취약하지 않다.

## 기술 정보

UID

`TWN_DISTILLERY_DRUNK_03`

[중첩 ID](../core-rules/conditions.md): `TWN_DISTILLERY_DRUNK_STATUS`

[상태 그룹](../core-rules/status-groups.md): [SG_Prone](technical/prone-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Unconscious](technical/unconscious-status-group.md), [SG_Drunk](technical/sg-drunk.md)

[중첩 우선순위](../core-rules/conditions.md): 3

[추가 속성](../core-rules/conditions.md): [ForceOverhead](technical/status-properties-forceoverhead.md)

## 상태: 회복 중

**[회복 중](recovering.md)**

지속 시간: 1 턴

- 티소볼드는 자기가 만든 술을 충분히 마셨다. 당분간은. 곧 다시 감각이 무뎌지고, 이 순환이 처음부터 다시 시작될 것이다.

## 비고

- 이 상태는 [감각 마비](numb.md) 상태를 대체한다.

## 의식 잃음 상태를 가진 크리처

- [티소볼드 쏜](../creatures/thisobald-thorm.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `TWN_DISTILLERY_DRUNK_STATUS`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 의식 잃음 | • 티소볼드가 자기 양조주를 과음했다. [방어력](../core-rules/armour-class.md)에 -5 페널티를 받고 참격, 관통, 타격, 천둥 피해에 [취약](../core-rules/resistances.md)해진다. |
| [적당히 취함](moderately-inebriated.md) | • 특제 양조주를 한 모금 마실 때마다 티소볼드는 더 취한다.<br>• 매력 및 민첩 [판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받으며, 임프의 환각을 보기 시작했다. |
| [만취](profoundly-intoxicated.md) | • 티소볼드는 과음으로 정신을 잃기 직전이다.<br>• 매력 및 민첩 [판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받으며, 환각이 계속된다. |
