---
id: gaseous-form
title_en: Gaseous Form
title_ko: 기체 형상
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Gaseous_Form
source_revision: 418809
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Spells that can be transcribed
- Actions
uids:
- Target_GaseousForm
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# 기체 형상 (Gaseous Form)

> 이에 대응하는 [사원소의 길](../../classes/subclasses/way-of-the-four-elements.md) 몽크 주문은 [안개 자세](../../features/actions/mist-stance.md) 문서를 참고한다.

**기체 형상**은 [3레벨 변환술 주문](../spells.md)이다. 주문시전자가 자신이나 아군을 안개 구름으로 변신시켜 공격을 피하고, 크기를 줄이고, 일부 내성 굴림에 이점을 얻을 수 있게 한다.

## 설명

자신이나 아군을 초소형 기체 구름으로 변신시킨다. 구름은 추락하지 않고, 좁은 틈을 통과할 수 있다. 피해를 입히기가 매우 어렵다.

구름은 [건강](../../core-rules/abilities/constitution.md), [민첩](../../core-rules/abilities/dexterity.md), [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 받는다.

변신한 동안 대상은 공격하거나 주문을 시전하거나 말할 수 없다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 근접: 1.5 m (5 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_GaseousForm`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), UnavailableInDialogs

## 상태: 기체 형상

**[기체 형상](../../conditions/gaseous-form-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 안개 구름으로 변신했다.
- 모든 비마법 피해에 [저항](../../core-rules/damage.md)을 가진다.
- [건강](../../core-rules/abilities/constitution.md), [민첩](../../core-rules/abilities/dexterity.md), [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 받는다.
- 크기가 [초소형](https://bg3.wiki/wiki/Creature_Size)이 된다.
- 공격하거나 주문을 시전하거나 말할 수 없다.
- 이 형상인 동안 대상의 근력과 민첩 수치는 10으로 고정된다.
- [출혈](../../conditions/bleeding.md)에 면역이다.

### 크리처: 기체 형상 (크리처)

| [근력](../../core-rules/abilities/strength.md) **10** | [민첩](../../core-rules/abilities/dexterity.md) **10** | [건강](../../core-rules/abilities/constitution.md) **10** |
|---|---|---|
| 방어력 | 방어력 | 10 |
| 크기 | 크기 | 초소형 |

- **[기체 형상 해제](https://bg3.wiki/wiki/Dismiss_Gaseous_Form)**: 기체 형상을 해제하고 원래 모습으로 돌아간다.

- **[비행](../../features/actions/fly-class-action.md) (이동 속도 (절반 비용))**: 목표 위치로 비행한다

- **[에테르체](https://bg3.wiki/wiki/Ethereal)**: 영향을 받는 개체는 실체가 없어 [밀치기](../../features/actions/shove.md)나 [던지기](../../features/actions/throw.md)의 대상이 되지 않고, [임기응변 근접 무기](../../features/actions/improvised-melee-weapon.md)로 쓰일 수 없다

## 습득 방법

클래스:

- 클래스 레벨 5: [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md), [포자의 회합](../../classes/subclasses/circle-of-the-spores.md) (회합 주문), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (언더다크)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 9: [무리지기](../../classes/subclasses/swarmkeeper.md)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

그 밖의 습득 방법:

- [3레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [기체 형상 두루마리](https://bg3.wiki/wiki/Scroll_of_Gaseous_Form)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- "좁은 틈을 통과할 수 있다"는 설명에는 좁은 틈(배관, 동물 굴, 고양이 구멍 등)을 지나 다른 권역으로 이동하는 것이 포함되며, 감옥 창살이나 문처럼 틈이 있는 '벽'을 통과하는 것도 포함된다.
- [기체 형상](../../conditions/gaseous-form-condition.md)인 동안 사용자는 [비행](../../disambiguation/fly.md)할 수 있다.
