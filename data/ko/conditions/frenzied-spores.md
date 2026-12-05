---
id: frenzied-spores
title_en: Frenzied Spores
title_ko: 광분 포자
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Frenzied_Spores
source_revision: 442919
source_lastmod: '2026-11-28T13:55:59Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- Has stack priority
- No status properties
- Conditions with shared stack IDs
- Conditions
uids:
- UND_GLUT_ENRAGE
- SIZE
---

# 광분 포자 (Frenzied Spores)

**광분 포자**

- 글럿의 생명력과 [근력](../core-rules/abilities/strength.md)이 증가한다.*[참고 사항 참조]* 더 많은 포자 주문을 사용할 수 있다.

## 기술 정보

UID

`UND_GLUT_ENRAGE`

[중첩 ID](../core-rules/conditions.md): `SIZE`

[상태 그룹](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md), [SG_Rage](technical/sg-rage.md)

[지속 시간 감소](../core-rules/conditions.md): N/A

[중첩 우선순위](../core-rules/conditions.md): 10

## 부여:

- **[비버뱅 포자](../features/actions/bibberbang-spores.md) (행동)**: 독성 비버뱅 포자를 방출해 [유독 연기](../core-rules/surfaces/noxious-fumes.md) 구름을 만든다. (재충전: [긴 휴식](../core-rules/resting.md).)

- **[가속 포자](../features/actions/haste-spores.md) (추가 행동)**: 흰 포자 구름을 방출한다. 구름에 들어온 크리처는 모두 [가속](https://bg3.wiki/wiki/Haste_Spores_(Condition)) 상태가 된다. (재충전: [긴 휴식](../core-rules/resting.md).)

- **[팀마스크 포자](../features/actions/timmask-spores-class-action.md) (행동)**: 크리처를 [혼미](befuddled-timmask-spores.md)하게 만들 수 있는 팀마스크 포자를 방출한다. (재충전: [긴 휴식](../core-rules/resting.md).)

## 광분 포자의 출처

- [글럿](../creatures/glut.md)이 파티에 적대적이 되면 자동으로 부여된다.

## 비고

- 영구적으로 [생명력](../core-rules/hit-points.md) 60과 근력 +4를 부여한다.

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `SIZE`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [확대](enlarged-duergar.md) | • [크기](https://bg3.wiki/wiki/Creature_Size)가 커진다.<br>• 무기 공격이 **1d4**의 추가 피해를 준다. [근력](../core-rules/abilities/strength.md) [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻는다. |
| [확대](enlarged.md) | • [크기](../core-rules/creature-size.md)가 커진다.<br>• 무기 공격이 **1d4**의 추가 피해를 준다. [근력](../core-rules/abilities/strength.md) [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻는다. |
| [확대](enlarged-size-instability.md) | • [크기](../core-rules/creature-size.md)가 커진다.<br>• 무기 공격이 **1d4**의 추가 피해를 준다. [근력](../core-rules/abilities/strength.md) [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻는다. |
| 광분 포자 | • 글럿의 생명력과 [근력](../core-rules/abilities/strength.md)이 증가한다.*[참고 사항 참조]* 더 많은 포자 주문을 사용할 수 있다. |
| [거인 형상](giant-form-condition.md) | • 영향을 받은 개체의 [크기](../core-rules/creature-size.md)가 커진다. 무기 공격이 1d6의 추가 피해를 준다. [임시 생명력](../core-rules/hit-points.md) 27을 얻고, 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻는다. |
| [거인의 격노](giants-rage-condition.md) | • [격노 중](rage-condition.md)이며 [크기](../core-rules/creature-size.md)가 커진다. 근접 무기와 즉석 무기로 2의 추가 피해(바바리안 9레벨에 3으로 증가)를,*[[참고 사항 참조](giants-rage-condition.md)]* 물체를 던질 때는 4의 추가 피해(바바리안 9레벨에 6으로 증가)를 준다. • 또한 [물리](../core-rules/damage.md) 피해에 [저항](../core-rules/resistances.md)을 얻고 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻는다. • [주문](../spells/spells.md)을 시전하거나 주문에 정신 집중할 수 없다. |
| [축소](reduced.md) | • [크기](../core-rules/creature-size.md)가 작아진다.<br>• 무기 공격의 피해가 **1d4** 감소하고, 영향을 받은 개체는 [근력](../core-rules/abilities/strength.md) [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.<br>• [운반 한도](../core-rules/carrying-capacity.md)도 25% 감소한다. |
| [축소](reduced-size-instability.md) | • [크기](../core-rules/creature-size.md)가 작아진다.<br>• 무기 공격의 피해가 **1d4** 감소한다. [근력](../core-rules/abilities/strength.md) [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.<br>• [운반 한도](../core-rules/carrying-capacity.md)가 25% 감소한다 |
| [축소](reduced-duergar.md) | • [크기](../core-rules/creature-size.md)가 작아진다.<br>• [방어력](../core-rules/armour-class.md)이 5 증가한다<br>• [근력](../core-rules/abilities/strength.md) [판정](../core-rules/abilities.md)과 근력 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.<br>• 무기 공격의 피해가 **1d4** 감소한다. |
