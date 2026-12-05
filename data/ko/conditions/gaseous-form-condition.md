---
id: gaseous-form-condition
title_en: Gaseous Form (condition)
title_ko: '기체 형상 (상태)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Gaseous_Form_(condition)
source_revision: 446764
source_lastmod: '2026-11-28T13:54:27Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Conditions with shared stack IDs
- Conditions
uids:
- GASEOUS_FORM
- MIST_FORM_VAMPIRE
- GASEOUS_FORM
---

# 기체 형상 (상태) (Gaseous Form (condition))

**기체 형상**

- 안개 구름으로 변신했다.
- 모든 비마법 피해에 [저항](../core-rules/damage.md)을 가진다.
- [건강](../core-rules/abilities/constitution.md), [민첩](../core-rules/abilities/dexterity.md), [근력](../core-rules/abilities/strength.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받는다.
- 크기가 [초소형](https://bg3.wiki/wiki/Creature_Size)이 된다.
- 공격하거나 주문을 시전하거나 말할 수 없다.
- 이 형상인 동안 대상의 근력과 민첩 수치는 10으로 고정된다.
- [출혈](bleeding.md)에 면역이다.

[변이](technical/polymorphed-status-group.md)

## 기술 정보

UIDs

`GASEOUS_FORM`

`MIST_FORM_VAMPIRE`

[중첩 ID](../core-rules/conditions.md): `GASEOUS_FORM`

[상태 그룹](../core-rules/status-groups.md): [SG_Polymorph](https://bg3.wiki/wiki/SG_Polymorph), [SG_DropForNonMutingDialog](technical/sg-dropfornonmutingdialog.md), [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

## 크리처: 기체 형상 (크리처)

| [근력](../core-rules/abilities/strength.md) **10** | [민첩](../core-rules/abilities/dexterity.md) **10** | [건강](../core-rules/abilities/constitution.md) **10** |
|---|---|---|
| 방어력 | 방어력 | 10 |
| 크기 | 크기 | 초소형 |

- **[기체 형상 해제](../features/actions/dismiss-gaseous-form.md)**: 기체 형태를 해제하고 원래 형상으로 돌아간다.

- **[비행](../features/actions/fly-class-action.md) (이동 속도 (절반 비용))**: 목표 위치로 날아간다

- **[에테르체](../features/passive/ethereal.md)**: 영향을 받은 개체는 무형이며 [밀쳐지거나](../features/actions/shove.md), [던져지거나](../features/actions/throw.md), [임기응변 근접 무기](../features/actions/improvised-melee-weapon.md)로 사용될 수 없다

## 지속 효과: 에테르체

[에테르체](../features/passive/ethereal.md)

영향을 받은 개체는 무형이며 [밀쳐지거나](../features/actions/shove.md), [던져지거나](../features/actions/throw.md), [임기응변 근접 무기](../features/actions/improvised-melee-weapon.md)로 사용될 수 없다

## 기체 형상의 출처

- [기체 형상 물약](../items/consumables/potion-of-gaseous-form.md)
- [기체 형상 두루마리](../items/consumables/scroll-of-gaseous-form.md)
- [기체 형상](../spells/level-3/gaseous-form.md)
- [안개 자세](../features/actions/mist-stance.md)
- [안개 탈출 (승천한 뱀파이어)](../features/actions/misty-escape-vampire-ascendant.md)
- [바람 타기](../spells/level-3/ride-the-winds.md)
- [바람 걸음](../spells/level-6/wind-walk.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `GASEOUS_FORM`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [에테르계로 점멸함](blinked-to-the-ethereal-plane.md) | • 영향을 받은 개체는 [에테르 차원](https://forgottenrealms.fandom.com/wiki/Ethereal_Plane)에 있으며, 그곳에서는 해를 입거나 보이거나 영향을 받지 않는다.<br>• 에테르 차원에 있는 동안 개체는 이동하거나 세계의 어떤 것과도 상호작용할 수 없다. 최대 6 m (20 ft)까지 순간이동하는 것은 선택할 수 있다.<br>• 각 턴 종료 시 물질계에 다시 나타날 확률이 있다. 전투가 끝나면 이 효과도 끝난다. |
| 기체 형상 | • 안개 구름으로 변신했다.<br>• 모든 비마법 피해에 [저항](../core-rules/damage.md)을 가진다.<br>• [건강](../core-rules/abilities/constitution.md), [민첩](../core-rules/abilities/dexterity.md), [근력](../core-rules/abilities/strength.md) [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받는다.<br>• 크기가 [초소형](https://bg3.wiki/wiki/Creature_Size)이 된다.<br>• 공격하거나 주문을 시전하거나 말할 수 없다.<br>• 이 형상인 동안 대상의 근력과 민첩 수치는 10으로 고정된다.<br>• [출혈](bleeding.md)에 면역이다. |
