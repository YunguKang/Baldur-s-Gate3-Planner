---
id: constricted
title_en: Constricted
title_ko: 조여짐
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Constricted
source_revision: 442455
source_lastmod: '2026-11-28T13:54:49Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions with shared stack IDs
- Damage Rider As Source
- Conditions
uids:
- BLIGHT_ENTANGLE
- ENSNARED
---

# 조여짐 (Constricted)

**조여짐**

- 영향받은 개체는 이동할 수 없다. 이 개체에 대한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 그 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다.
- 이 개체는 턴마다 2d6+2 [관통](../core-rules/damage-types/piercing.md) 및 1d4 [사령](../core-rules/damage-types/necrotic.md) 피해를 받는다.
- [돕기](../features/actions/help.md)로 제거할 수 있다.

## 기술 정보

UID

`BLIGHT_ENTANGLE`

[중첩 ID](../core-rules/conditions.md): `ENSNARED`

[상태 그룹](../core-rules/status-groups.md): [SG_Restrained](technical/restrained-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Surface](technical/sg-surface.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[추가 속성](../core-rules/conditions.md): [TickingWithSource](technical/status-properties-tickingwithsource.md)

## 조여짐의 출처

- [조이기](../features/actions/constrict.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `ENSNARED`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 조여짐 | • 영향받은 개체는 이동할 수 없다. 이 개체에 대한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 그 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다.<br>• 이 개체는 턴마다 2d6+2 [관통](../core-rules/damage-types/piercing.md) 및 1d4 [사령](../core-rules/damage-types/necrotic.md) 피해를 받는다.<br>• [돕기](../features/actions/help.md)로 제거할 수 있다. |
| [올가미에 걸림](ensnared.md) | • 영향받은 개체는 이동할 수 없다.<br>• 이 개체에 대한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 그 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다. |
| [얽힘](entangled.md) | • 이동할 수 없다.<br>• 이 크리처에 대한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 이 크리처의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다. |
| [사령술 구속](necromantic-restraints.md) | • 영향받은 개체는 이동할 수 없다. |
| [그림자 저주에 걸린 덩굴](shadow-cursed-vines-condition.md) | • 영향받은 개체는 이동할 수 없고 턴마다 1d4 [사령](../core-rules/damage-types/necrotic.md)[DRS](../core-rules/damage-mechanics.md) 피해를 받는다. 이 개체에 대한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 그 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다. |
| [위브에 묶인 덩굴](weavebound-vines.md) | • 위브 그 자체로 빚은 덩굴 - 실로 색다른 마법이다.<br>• 영향받은 개체를 행동 불능으로 만든다. 개체가 공격받으면 해제된다. |
