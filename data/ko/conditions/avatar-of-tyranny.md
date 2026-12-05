---
id: avatar-of-tyranny
title_en: Avatar of Tyranny
title_ko: '폭정의 아바타'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Avatar_of_Tyranny
source_revision: 446234
source_lastmod: '2026-11-28T13:55:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Conditions
- Immune to Thunder
- Immune to Fire
- Immune to Force
uids:
- WYR_GORTASH_BANE_BUFF
- WYR_GORTASH_BANE_BUFF
---

# 폭정의 아바타 (Avatar of Tyranny)

**폭정의 아바타**

- 베인이 고타쉬를 도우러 왔다! 고타쉬는 150의 [임시 생명력](../core-rules/hit-points.md)을 얻고, [근력](../core-rules/abilities/strength.md) [판정](../core-rules/abilities.md)과 [근력](../core-rules/abilities/strength.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻는다... 그리고 이제 무시무시한 새 힘을 지녔다!
- 영향을 받은 개체는 비무장 공격에 1d4의 [타격](../core-rules/damage-types/bludgeoning.md) 피해를 추가로 얻고, [천둥](../core-rules/damage-types/thunder.md), [화염](../core-rules/damage-types/fire.md), [역장](../core-rules/damage-types/force.md) 피해에 [면역](../core-rules/resistances.md)을 얻는다.

## 기술 정보

UID

`WYR_GORTASH_BANE_BUFF`

[중첩 ID](../core-rules/conditions.md): `WYR_GORTASH_BANE_BUFF`

[상태 그룹](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

## 부여:

- **[베인의 움켜쥔 주먹](../spells/level-6/the-closed-fist-of-bane.md) (추가 행동)**: 저주받은 자 베인의 신성한 형상을 불러낸다 - 라운드가 끝날 때까지 공중에 떠 있다가 떨어지는 주먹으로, 아래에 있는 모두를 짓눌러 12d10의 [역장](../core-rules/damage-types/force.md) 피해를 준다.

- **[폭군의 속박](../spells/level-6/tyrants-bindings.md) (추가 행동)**: 대상을 묶는 무거운 마법 사슬을 만들어 [이동](../core-rules/resources.md) 속도를 절반으로 줄인다. 다음 턴 시작 시에도 사슬이 남아 있으면 사슬이 끊어지며 모든 대상에게 8d8의 [역장](../core-rules/damage-types/force.md) 피해를 준다.

- **[강화된 비무장 타격](../features/actions/empowered-unarmed-strike.md) (행동)**: 베인의 부정한 힘으로 축복받아 1d4 + 근력 수정치의 [타격](../core-rules/damage-types/bludgeoning.md) 피해와 4d8 + 근력 수정치의 [역장](../core-rules/damage-types/force.md) 피해를 준다. (재충전: 턴마다.)

## 지속 효과: 추가 공격

[추가 공격](../features/passive/extra-attack.md)

비무장 공격이나 무기 공격을 한 뒤 자유 공격을 한 번 더 할 수 있다.

## 비고

- 폭정의 아바타는 고타쉬에게 [근력](../core-rules/abilities/strength.md) +4와 [추가 공격](../features/passive/extra-attack.md)알 수 없는 행동도 부여한다.

## 폭정의 아바타의 출처

- [검은 손 불러내기](../features/actions/invoke-the-black-hand.md)
