---
id: searing-smite
title_en: Searing Smite
title_ko: 타오르는 강타
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Searing_Smite
source_revision: 405755
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Actions
- Bonus actions
- Sources of Fire damage
uids:
- Target_Smite_Searing
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 1 Spell Slot
  'Damage: 2~12': Normal weapon damage + 1d6 Fire + 1d6 Fire (Per turn)
  Details:
  - Attack Roll
  - 'Range: Normal weapon range'
  - Concentration
---

# 타오르는 강타 (Searing Smite)

**타오르는 강타**는 [1레벨 방출술 주문](../spells.md)이다. 주문시전자의 근접 무기가 백열하듯 타올라, 명중 시 대상을 불태운다.

## 설명

무기가 백열하듯 타오릅니다. 무기 피해에 더해 1d6의 [화염](../../core-rules/damage-types/fire.md) 피해를 추가로 주고 대상에게 [타오르는 강타](../../conditions/searing-smite-condition.md) 표식을 남깁니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **명중 시 비용**: [추가 행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **피해: 2~12**: 일반 무기 피해+ 1d6 [화염](../../core-rules/damage-types/fire.md)+ 1d6 [화염](../../core-rules/damage-types/fire.md) (턴마다)
- **세부 정보**
  - [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 일반 무기 사거리
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 더 높은 레벨로 시전하면 1레벨을 초과하는 주문 슬롯 레벨마다 최초 피해로 1d6의 [화염](../../core-rules/damage-types/fire.md) 피해를 추가로 준다.

## 기술 정보

UID

`Target_Smite_Searing`

주문 플래그

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 타오르는 강타

**[타오르는 강타](../../conditions/searing-smite-condition.md)**

지속 시간: 10턴

[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 턴마다 1d6의 [화염](../../core-rules/damage-types/fire.md) 피해를 받는다.
- 대상이 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)에 성공하면 상태가 끝난다.

## 습득 방법

클래스:

- 클래스 레벨 2: [팔라딘](../../classes/paladin.md)

종족:

- 캐릭터 레벨 3: [자리엘 티플링](../../races/tiefling.md)

(*캐릭터 레벨*은 멀티클래스 캐릭터의 모든 클래스 레벨을 합한 값이다.)

아이템으로 부여:

- [하늘파괴자](../../equipment/weapons/skybreaker.md) (재충전: [긴 휴식](../../core-rules/resting.md))

## 비고

- [자리엘 티플링](../../races/tiefling.md)은 고유 변형인 [아베르누스의 유산: 타오르는 강타](https://bg3.wiki/wiki/Legacy_of_Avernus:_Searing_Smite)를 얻는다. 이 주문은 [긴 휴식](../../core-rules/resting.md)마다 한 번 시전할 수 있고 주문 슬롯을 소모하지 않는다.
- 작동 방식에 관한 추가 정보는 [강타](../other/smite.md)를 참조.
- 타오르는 강타의 주문 영창은 **Ardē**로, 라틴어 명령형 *"타올라라/불타라!"*이다.
