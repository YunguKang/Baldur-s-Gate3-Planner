---
id: necromantic-restraints
title_en: Necromantic Restraints
title_ko: '사령술 구속'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Necromantic_Restraints
source_revision: 444099
source_lastmod: '2026-11-28T13:56:38Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack type (temp)
- No stack priority (temp)
- Has tick type
- Has status properties
- Conditions with shared stack IDs
- Damage Rider As Source
- Conditions
uids:
- COL_NECROMANCERCAGE_ENTANGLED
- ENSNARED
---

# 사령술 구속 (Necromantic Restraints)

**사령술 구속**

- 영향받은 개체는 이동할 수 없다.

## 기술 정보

UID

`COL_NECROMANCERCAGE_ENTANGLED`

[중첩 ID](../core-rules/conditions.md): `ENSNARED`

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## 사령술 구속의 출처

- [불경한 자궁에 속박됨](profane-womb-bound.md)

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `ENSNARED`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [조여짐](constricted.md) | • 영향받은 개체는 이동할 수 없다. 이 개체를 대상으로 하는 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 얻고, 이 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다.<br>• 개체는 턴마다 2d6+2 [관통](../core-rules/damage-types/piercing.md) 피해와 1d4 [사령](../core-rules/damage-types/necrotic.md) 피해를 받는다.<br>• [돕기](../features/actions/help.md)로 제거할 수 있다. |
| [올가미에 걸림](ensnared.md) | • 영향받은 개체는 이동할 수 없다.<br>• 이 개체를 대상으로 하는 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 얻고, 이 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다. |
| [얽힘](entangled.md) | • 이동할 수 없다.<br>• 이 크리처를 대상으로 하는 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 얻고, 이 크리처의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다. |
| 사령술 구속 | • 영향받은 개체는 이동할 수 없다. |
| [그림자 저주에 걸린 덩굴](shadow-cursed-vines-condition.md) | • 영향받은 개체는 이동할 수 없고 턴마다 1d4 [사령](../core-rules/damage-types/necrotic.md)[DRS](../core-rules/damage-mechanics.md) 피해를 받는다. 이 개체를 대상으로 하는 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 얻고, 이 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다. |
| [위브에 묶인 덩굴](weavebound-vines.md) | • 위브 그 자체로 빚어낸 덩굴 - 참으로 이단적인 마법이다.<br>• 영향받은 개체를 행동 불능으로 만든다. 개체가 공격받으면 해제된다. |
