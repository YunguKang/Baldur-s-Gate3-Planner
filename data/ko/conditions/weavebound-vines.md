---
id: weavebound-vines
title_en: Weavebound Vines
title_ko: 위브에 묶인 덩굴
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Weavebound_Vines
source_revision: 445682
source_lastmod: '2026-11-28T13:56:24Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- Conditions without sources
- Has status groups
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Damage Rider As Source
- Conditions
uids:
- TWN_ARABELLAPOWERS_ARABELLAVINES
- ENSNARED
---

# 위브에 묶인 덩굴 (Weavebound Vines)

**위브에 묶인 덩굴**

- 위브 그 자체로 엮은 덩굴. 매우 이례적인 마법이다.
- 영향을 받은 개체를 행동 불능으로 만든다. 이 개체가 공격받으면 해제된다.

## 기술 정보

UID

`TWN_ARABELLAPOWERS_ARABELLAVINES`

[중첩 ID](../core-rules/conditions.md): `ENSNARED`

[상태 그룹](../core-rules/status-groups.md): [SG_Restrained](technical/restrained-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Surface](technical/sg-surface.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[중첩 우선순위](../core-rules/conditions.md): 3

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## 같은 중첩 ID를 가진 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `ENSNARED`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [조여짐](constricted.md) | • 영향을 받은 개체는 이동할 수 없다. 이 개체를 대상으로 한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 이 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다.<br>• 이 개체는 턴마다 2d6+2 [관통](../core-rules/damage-types/piercing.md) 피해와 1d4 [사령](../core-rules/damage-types/necrotic.md) 피해를 받는다.<br>• [돕기](../features/actions/help.md)로 제거할 수 있다. |
| [올가미에 걸림](ensnared.md) | • 영향을 받은 개체는 이동할 수 없다.<br>• 이 개체를 대상으로 한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 이 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다. |
| [얽힘](entangled.md) | • 이동할 수 없다.<br>• 이 크리처를 대상으로 한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 이 크리처의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다. |
| [사령술 구속](necromantic-restraints.md) | • 영향을 받은 개체는 이동할 수 없다. |
| [그림자 저주에 걸린 덩굴](shadow-cursed-vines-condition.md) | • 영향을 받은 개체는 이동할 수 없고 턴마다 1d4 [사령](../core-rules/damage-types/necrotic.md)[DRS](../core-rules/damage-mechanics.md) 피해를 받는다. 이 개체를 대상으로 한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 받고, 이 개체의 명중 굴림과 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)은 [불리점](../core-rules/advantage.md)을 받는다. |
| 위브에 묶인 덩굴 | • 위브 그 자체로 엮은 덩굴. 매우 이례적인 마법이다.<br>• 영향을 받은 개체를 행동 불능으로 만든다. 이 개체가 공격받으면 해제된다. |
