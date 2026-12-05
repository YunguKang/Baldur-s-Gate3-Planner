---
id: shadow-cursed-vines-condition
title_en: Shadow-Cursed Vines (condition)
title_ko: 그림자 저주에 걸린 덩굴 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Shadow-Cursed_Vines_(condition)
source_revision: 436876
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No status properties (temp)
- Damage Rider As Source
- Has status groups
- Has tick type
- Has stack priority
- Conditions with shared stack IDs
- Conditions
uids:
- SHADOW_CURSED_VINES
- ENSNARED
---

# 그림자 저주에 걸린 덩굴 (상태) (Shadow-Cursed Vines (condition))

**그림자 저주에 걸린 덩굴**

- 영향받은 개체는 이동할 수 없고 턴마다 1d4 [사령](../core-rules/damage-types/necrotic.md)[DRS](../core-rules/damage-mechanics.md) 피해를 받는다. 이 개체에 대한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 그 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다.

## 기술 정보

UID

`SHADOW_CURSED_VINES`

[중첩 ID](../core-rules/conditions.md): `ENSNARED`

[상태 그룹](../core-rules/status-groups.md): [SG_Restrained](technical/restrained-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Surface](technical/sg-surface.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[중첩 우선순위](../core-rules/conditions.md): 3

## 비고

그림자 저주에 걸린 덩굴 지형은 그림자 저주에 걸리지 않은 자연 덩굴이나 다른 식물성 얽힘의 출처와 달리 [화염 피해](../core-rules/damage.md)의 출처로 파괴할 수 없다. 다만 다른 [지면 효과](../core-rules/surfaces/surfaces.md)처럼 작동하며, 다른 지면 효과로 대체될 수 있다.

## 그림자 저주에 걸린 덩굴의 출처

- [그림자 저주에 걸린 덩굴](../core-rules/surfaces/shadow-cursed-vines.md)
- [암영의 얽힘](../features/actions/umbral-tangle.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `ENSNARED`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [조여짐](constricted.md) | • 영향받은 개체는 이동할 수 없다. 이 개체에 대한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 그 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다.<br>• 개체는 턴마다 2d6+2 [관통](../core-rules/damage-types/piercing.md) 및 1d4 [사령](../core-rules/damage-types/necrotic.md) 피해를 받는다.<br>• [돕기](../features/actions/help.md)로 제거할 수 있다. |
| [올가미에 걸림](ensnared.md) | • 영향받은 개체는 이동할 수 없다.<br>• 이 개체에 대한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 그 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다. |
| [얽힘](entangled.md) | • 이동할 수 없다.<br>• 이 크리처에 대한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 크리처의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다. |
| [사령술 구속](necromantic-restraints.md) | • 영향받은 개체는 이동할 수 없다. |
| 그림자 저주에 걸린 덩굴 | • 영향받은 개체는 이동할 수 없고 턴마다 1d4 [사령](../core-rules/damage-types/necrotic.md)[DRS](../core-rules/damage-mechanics.md) 피해를 받는다. 이 개체에 대한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 그 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다. |
| [위브에 묶인 덩굴](weavebound-vines.md) | • 위브 그 자체로 빚은 덩굴 - 실로 색다른 마법이다.<br>• 영향받은 개체를 행동 불능으로 만든다. 개체가 공격받으면 해제된다. |
