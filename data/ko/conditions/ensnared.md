---
id: ensnared
title_en: Ensnared
title_ko: 올가미에 걸림
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Ensnared
source_revision: 442977
source_lastmod: '2026-11-28T13:54:15Z'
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
- ENSNARED
- ENSNARED
---

# 올가미에 걸림 (Ensnared)

> 이 문서는 [드라이어드](../creatures/dryad-conjure-woodland-being.md)가 거는 올가미에 걸림 상태를 다룬다. [올가미 타격](../spells/level-1/ensnaring-strike.md)이 거는 상태에 대해서는 [올가미에 걸림 (올가미 타격)](ensnared-ensnaring-strike.md) 문서를 참조. 클래스 행동 [그물](../features/actions/net.md)이 거는 상태에 대해서는 [올가미에 걸림 (그물)](ensnared-net.md) 문서를 참조.

**올가미에 걸림**

- 영향받은 개체는 이동할 수 없다.
- 이 개체에 대한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 그 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다.

## 기술 정보

UID

`ENSNARED`

[중첩 ID](../core-rules/conditions.md): `ENSNARED`

[상태 그룹](../core-rules/status-groups.md): [SG_Restrained](technical/restrained-status-group.md), [SG_Condition](technical/sg-condition.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## 비고

- 게임이 빨간 화살표로 경고하더라도, 올가미에 걸린 크리처는 기회 공격을 할 수 없다.

## 올가미에 걸림의 출처

- [뒤틀린 참나무 지팡이](../equipment/weapons/twisted-oak-crook.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `ENSNARED`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [조여짐](constricted.md) | • 영향받은 개체는 이동할 수 없다. 이 개체에 대한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 그 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다.<br>• 개체는 턴마다 2d6+2 [관통](../core-rules/damage-types/piercing.md) 및 1d4 [사령](../core-rules/damage-types/necrotic.md) 피해를 받는다.<br>• [돕기](../features/actions/help.md)로 제거할 수 있다. |
| 올가미에 걸림 | • 영향받은 개체는 이동할 수 없다.<br>• 이 개체에 대한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 그 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다. |
| [얽힘](entangled.md) | • 이동할 수 없다.<br>• 이 크리처에 대한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 크리처의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다. |
| [사령술 구속](necromantic-restraints.md) | • 영향받은 개체는 이동할 수 없다. |
| [그림자 저주에 걸린 덩굴](shadow-cursed-vines-condition.md) | • 영향받은 개체는 이동할 수 없고 턴마다 1d4 [사령](../core-rules/damage-types/necrotic.md)[DRS](../core-rules/damage-mechanics.md) 피해를 받는다. 이 개체에 대한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 그 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다. |
| [위브에 묶인 덩굴](weavebound-vines.md) | • 위브 그 자체로 빚은 덩굴 - 실로 색다른 마법이다.<br>• 영향받은 개체를 행동 불능으로 만든다. 개체가 공격받으면 해제된다. |
