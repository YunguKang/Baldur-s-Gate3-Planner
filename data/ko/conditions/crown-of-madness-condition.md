---
id: crown-of-madness-condition
title_en: Crown of Madness (condition)
title_ko: '광기의 왕관 (상태)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Crown_of_Madness_(condition)
source_revision: 446418
source_lastmod: '2026-11-28T13:54:08Z'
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
- CROWN_OF_MADNESS
- CROWN_OF_MADNESS
---

# 광기의 왕관 (상태) (Crown of Madness (condition))

**광기의 왕관**

- 마법적인 광기에 사로잡혔다. 주문시전자를 제외한 가장 가까운 크리처를 공격한다.

[매혹](technical/charmed-status-group.md)

## 기술 정보

UID

`CROWN_OF_MADNESS`

[중첩 ID](../core-rules/conditions.md): `CROWN_OF_MADNESS`

[상태 그룹](../core-rules/status-groups.md): [SG_Charmed](https://bg3.wiki/wiki/SG_Charmed), [SG_Condition](technical/sg-condition.md), [SG_Mad](technical/sg-mad.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md), [LoseControl](technical/status-properties-losecontrol.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 영향을 받은 파티원은 게임 AI가 완전히 조종하며, 예상치 못한 방식으로 행동할 수 있다.

## 광기의 왕관의 출처

- [광기의 왕관 두루마리](../items/consumables/scroll-of-crown-of-madness.md)
- [광기의 왕관](../spells/level-2/crown-of-madness.md)
- [왕관의 일격](../features/actions/crowning-strike.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `CROWN_OF_MADNESS`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [광폭화](berserk-condition.md) | • 광란의 분노가 영향을 받은 개체의 육신을 뒤흔든다. 개체의 [다중 공격](../features/actions/multiattack-flesh.md)은 각각 1d8의 [타격](../core-rules/damage-types/bludgeoning.md) 피해를 추가로 주고 대상을 [넘어짐](prone.md) 상태로 만든다<br>• 또한 참격, 관통, 타격 피해에 [저항](../core-rules/resistances.md)을 얻고, 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻는다.<br>• 영향을 받은 개체가 생명력을 모두 회복하면 이 광분은 끝난다. |
| 광기의 왕관 | • 마법적인 광기에 사로잡혔다. 주문시전자를 제외한 가장 가까운 크리처를 공격한다. |
| [그림자 빙의](shadow-possession.md) | • 영향을 받은 개체는 광분한 그림자에 빙의되어 가장 가까운 크리처를 공격한다. 개체의 무기 공격은 1d4의 [사령](../core-rules/damage-types/necrotic.md) 피해를 추가로 준다. |
