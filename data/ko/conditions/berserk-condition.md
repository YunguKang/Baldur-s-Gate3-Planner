---
id: berserk-condition
title_en: Berserk (condition)
title_ko: '광폭화 (상태)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Berserk_(condition)
source_revision: 446253
source_lastmod: '2026-11-28T13:54:59Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- SHA_NECROMANCER_FLESH_BERSERK
- CROWN_OF_MADNESS
---

# 광폭화 (상태) (Berserk (condition))

**광폭화**

- 광란의 격노가 영향을 받은 개체의 살을 뒤흔든다. [다중 공격](../features/actions/multiattack-flesh.md)이 각각 1d8 [타격](../core-rules/damage-types/bludgeoning.md) 피해를 추가로 주고 대상을 [넘어짐](prone.md) 상태로 만든다
- 또한 참격, 관통, 타격 피해에 [저항](../core-rules/resistances.md)을 얻고 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받는다.
- 이 광분은 영향을 받은 개체가 생명력을 모두 회복하면 끝난다.

## 기술 정보

UID

`SHA_NECROMANCER_FLESH_BERSERK`

[중첩 ID](../core-rules/conditions.md): `CROWN_OF_MADNESS`

[상태 그룹](../core-rules/status-groups.md): [SG_Mad](technical/sg-mad.md), [SG_Rage](technical/sg-rage.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[추가 속성](../core-rules/conditions.md): [LoseControl](technical/status-properties-losecontrol.md)

## 비고

- 영향을 받은 파티원은 게임 AI가 완전히 조종하며, AI는 예상치 못한 방식으로 행동할 수 있다.

## 광폭화의 출처

- [비대한 격노](../features/actions/corpulent-rage.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `CROWN_OF_MADNESS`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 광폭화 | • 광란의 격노가 영향을 받은 개체의 살을 뒤흔든다. [다중 공격](../features/actions/multiattack-flesh.md)이 각각 1d8 [타격](../core-rules/damage-types/bludgeoning.md) 피해를 추가로 주고 대상을 [넘어짐](prone.md) 상태로 만든다<br>• 또한 참격, 관통, 타격 피해에 [저항](../core-rules/resistances.md)을 얻고 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받는다.<br>• 이 광분은 영향을 받은 개체가 생명력을 모두 회복하면 끝난다. |
| [광기의 왕관](crown-of-madness-condition.md) | • 마법적인 광기에 사로잡혔다. 주문시전자를 제외한 가장 가까운 크리처를 공격한다. |
| [그림자 빙의](shadow-possession.md) | • 영향을 받은 개체는 광분한 그림자에 빙의되어 가장 가까운 크리처를 공격한다. 무기 공격이 1d4 [사령](../core-rules/damage-types/necrotic.md) 피해를 추가로 준다. |
