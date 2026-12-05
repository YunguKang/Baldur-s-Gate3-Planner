---
id: rage-wolf-heart-condition
title_en: 'Rage: Wolf Heart (condition)'
title_ko: '격노: 늑대의 심장 (상태)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Rage:_Wolf_Heart_(condition)
source_revision: 447662
source_lastmod: '2026-11-28T13:54:22Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- Has status groups
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- RAGE_TOTEM_WOLF
- RAGE
---

# 격노: 늑대의 심장 (상태) (Rage: Wolf Heart (condition))

**격노: 늑대의 심장**

- [선동의 울부짖음](../features/actions/inciting-howl.md)을 사용할 수 있고, 아군은 2 m (7 ft) 이내의 적에 대한 근접 [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻는다.
- 근접 무기와 즉석 무기로 공격할 때, 그리고 물체를 던질 때 2(9레벨에 3으로 증가)의 피해를 추가로 준다.
- 또한 [물리](../core-rules/damage.md) 피해에 [저항](../core-rules/resistances.md)을 얻고, 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻는다.
- [주문](../spells/spells.md)을 시전하거나 주문에 집중할 수 없다.

바바리안이 지난 턴 이후 적을 공격하지 않았거나 피해를 받지 않았다면 격노가 일찍 끝난다.

## 기술 정보

UID

`RAGE_TOTEM_WOLF`

[중첩 ID](../core-rules/conditions.md): `RAGE`

[상태 그룹](../core-rules/status-groups.md): [SG_Rage](technical/sg-rage.md), [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[중첩 우선순위](../core-rules/conditions.md): 6

[추가 속성](../core-rules/conditions.md): [UnavailableInActiveRoll](technical/status-properties-unavailableinactiveroll.md)

## 부여:

- **[격노 종료](../features/actions/end-rage.md) (추가 행동)**: 추가 행동을 사용해 격노를 끝낸다.

## 상태: 격노: 늑대의 심장의 먹잇감

**[격노: 늑대의 심장의 먹잇감](rage-wolf-hearts-prey.md)**

반경: 2 m (7 ft)

- 격노 중인 늑대의 심장 바바리안 근처에 서 있다.
- 바바리안의 아군은 이 크리처에 대한 근접 [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻는다.

## 격노: 늑대의 심장의 출처

- [격노: 늑대의 심장](../features/actions/rage-wolf-heart.md)

## 같은 중첩 ID를 가진 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `RAGE`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [광분](frenzied.md) | • 근접 무기와 즉석 무기로 공격할 때, 그리고 물체를 던질 때 2(9레벨에 3으로 증가)의 피해를 추가로 준다.<br>• 또한 [물리 피해](../core-rules/damage.md)에 저항을 얻고, 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻는다.<br>• [주문](../spells/spells.md)을 시전하거나 주문에 집중할 수 없다. |
| [격노](rage-condition.md) | • 근접 무기, 즉석 무기, 비무장 타격으로 공격할 때, 그리고 물체를 던질 때 2(9레벨에 3으로 증가)의 피해를 추가로 준다.<br>• [물리](../core-rules/damage.md) 피해에 [저항](../core-rules/resistances.md)을 얻고, 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻는다.<br>• [주문](../spells/spells.md)을 시전하거나 주문에 집중할 수 없다. |
| [격노](rage-boar-condition.md) | • 근접 공격으로 2 + 1d4의 [참격](../core-rules/damage-types/slashing.md)*[[참고 사항 참조](rage-boar-condition.md)]* 피해를 추가로 준다.<br>• [확대](enlarged.md)*[[참고 사항 참조](rage-boar-condition.md)]* 상태가 된다.<br>• 물리 피해에 [저항](../core-rules/resistances.md)을 얻고, 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻는다.<br>• [광란의 일격 (멧돼지)](../features/actions/frenzied-strike-boar.md)을 사용할 수 있다.<br>• 멧돼지가 지난 턴 이후 적을 공격하지 않았거나 피해를 받지 않았다면 격노가 일찍 끝난다. |
| [격노: 곰의 심장](rage-bear-heart-condition.md) | • 근접 무기와 즉석 무기로 공격할 때, 그리고 물체를 던질 때 2(9레벨에 3으로 증가)의 피해를 추가로 준다.<br>• 또한 [정신](../core-rules/damage-types/psychic.md) 피해를 제외한 모든 피해에 [저항](../core-rules/resistances.md)을 얻고, 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻는다.<br>• [주문](../spells/spells.md)을 시전하거나 주문에 집중할 수 없다. |
| [격노: 독수리의 심장](rage-eagle-heart-condition.md) | • [질주](https://bg3.wiki/wiki/Dash_(Bonus_Action))를 [추가 행동](../core-rules/resources.md)으로 사용할 수 있고, 적은 [기회 공격](../features/passive/opportunity-attack.md)에 [불리점](../core-rules/advantage.md)을 받는다.<br>• 근접 무기와 즉석 무기로 공격할 때, 그리고 물체를 던질 때 2(9레벨에 3으로 증가)의 피해를 추가로 준다.<br>• 또한 [물리](../core-rules/damage.md) 피해에 [저항](../core-rules/resistances.md)을 얻고, 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻는다.<br>• [주문](../spells/spells.md)을 시전하거나 주문에 집중할 수 없다. |
| [격노: 엘크의 심장](rage-elk-heart-condition.md) | • [이동 속도](../core-rules/resources.md)가 4.5 m (15 ft) 증가하고 [원초의 쇄도](../features/actions/primal-stampede.md)를 사용할 수 있다.<br>• 근접 무기와 즉석 무기로 공격할 때, 그리고 물체를 던질 때 2(9레벨에 3으로 증가)의 피해를 추가로 준다.<br>• 또한 [물리](../core-rules/damage.md) 피해에 [저항](../core-rules/resistances.md)을 얻고, 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻는다.<br>• [주문](../spells/spells.md)을 시전하거나 주문에 집중할 수 없다. |
| [격노: 호랑이의 심장](rage-tiger-heart-condition.md) | • [도약](../features/actions/jump.md) 거리가 4.5 m (15 ft) 증가하고 [호랑이의 피의 갈증](../features/actions/tigers-bloodlust.md)을 사용할 수 있다.<br>• 근접 무기와 즉석 무기로 공격할 때, 그리고 물체를 던질 때 2(9레벨에 3으로 증가)의 피해를 추가로 준다.<br>• 또한 [물리](../core-rules/damage.md) 피해에 [저항](../core-rules/resistances.md)을 얻고, 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻는다.<br>• [주문](../spells/spells.md)을 시전하거나 주문에 집중할 수 없다. |
| 격노: 늑대의 심장 | • [선동의 울부짖음](../features/actions/inciting-howl.md)을 사용할 수 있고, 아군은 2 m (7 ft) 이내의 적에 대한 근접 [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻는다.<br>• 근접 무기와 즉석 무기로 공격할 때, 그리고 물체를 던질 때 2(9레벨에 3으로 증가)의 피해를 추가로 준다.<br>• 또한 [물리](../core-rules/damage.md) 피해에 [저항](../core-rules/resistances.md)을 얻고, 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻는다.<br>• [주문](../spells/spells.md)을 시전하거나 주문에 집중할 수 없다. |
