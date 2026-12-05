---
id: blinked-to-the-ethereal-plane
title_en: Blinked to the Ethereal Plane
title_ko: '에테르계로 점멸함'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Blinked_to_the_Ethereal_Plane
source_revision: 444875
source_lastmod: '2026-11-28T13:54:59Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- No stack priority
- No status properties
- Conditions with shared stack IDs
- Conditions
uids:
- GASEOUSFORM_BLINK
- GASEOUS_FORM
---

# 에테르계로 점멸함 (Blinked to the Ethereal Plane)

**에테르계로 점멸함**

- 영향을 받은 개체는 [에테르 차원](https://forgottenrealms.fandom.com/wiki/Ethereal_Plane)에 있으며, 그곳에서는 해를 입거나 보이거나 영향을 받지 않는다.
- 에테르 차원에 있는 동안 개체는 이동하거나 세계의 어떤 것과도 상호작용할 수 없다. 최대 6 m (20 ft)까지 순간이동하는 것은 선택할 수 있다.
- 각 턴 종료 시 물질계에 다시 나타날 확률이 있다. 전투가 끝나면 이 효과도 끝난다.

[변이](technical/polymorphed-status-group.md)

## 기술 정보

UID

`GASEOUSFORM_BLINK`

[중첩 ID](../core-rules/conditions.md): `GASEOUS_FORM`

[상태 그룹](../core-rules/status-groups.md): [SG_Polymorph](https://bg3.wiki/wiki/SG_Polymorph), [SG_DropForNonMutingDialog](technical/sg-dropfornonmutingdialog.md), [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

## 부여:

- **[점멸: 순간이동](../features/actions/blink-teleport.md)**: 에테르 차원을 통해 순식간에 순간이동해, 원래 위치에서 최대 6 m / 20 ft 떨어진 물리 세계에 다시 나타난다.

- **[에테르 차원 떠나기](../features/actions/leave-ethereal-plane.md)**: 물질계로 돌아간다.

## 비고

- 이 상태는 캐릭터를 [출혈](bleeding.md)에 면역으로 만든다.
- 기술적으로 이 상태는 캐릭터를 점멸: 순간이동과 에테르 차원 떠나기 행동을 가진 기체 '크리처'로 변신시킨다.

## 에테르계로 점멸함의 출처

- [점멸](blink-condition.md)
- [점멸](../spells/level-3/blink.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `GASEOUS_FORM`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 에테르계로 점멸함 | • 영향을 받은 개체는 [에테르 차원](https://forgottenrealms.fandom.com/wiki/Ethereal_Plane)에 있으며, 그곳에서는 해를 입거나 보이거나 영향을 받지 않는다.<br>• 에테르 차원에 있는 동안 개체는 이동하거나 세계의 어떤 것과도 상호작용할 수 없다. 최대 6 m (20 ft)까지 순간이동하는 것은 선택할 수 있다.<br>• 각 턴 종료 시 물질계에 다시 나타날 확률이 있다. 전투가 끝나면 이 효과도 끝난다. |
| [기체 형상](gaseous-form-condition.md) | • 안개 구름으로 변신했다.<br>• 모든 비마법 피해에 [저항](../core-rules/damage.md)을 가진다.<br>• [건강](../core-rules/abilities/constitution.md), [민첩](../core-rules/abilities/dexterity.md), [근력](../core-rules/abilities/strength.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받는다.<br>• 크기가 [초소형](https://bg3.wiki/wiki/Creature_Size)이 된다.<br>• 공격하거나 주문을 시전하거나 말할 수 없다.<br>• 이 형상인 동안 대상의 근력과 민첩 수치는 10으로 고정된다.<br>• [출혈](bleeding.md)에 면역이다. |
