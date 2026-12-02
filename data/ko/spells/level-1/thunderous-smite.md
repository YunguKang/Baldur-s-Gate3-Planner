---
id: thunderous-smite
title_en: Thunderous Smite
title_ko: 천둥의 강타
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Thunderous_Smite
source_revision: 405897
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Evocation spells
- Strength saving throws
- Melee weapon attacks
- Actions
- Bonus actions
- Sources of Thunder damage
- Bugs
uids:
- Target_Smite_Thunderous
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 1 Spell Slot
  'Damage: 2~12': Normal weapon damage + 2d6 Thunder
  Details:
  - Melee Weapon Attack Roll
  - 'STR Save (Spell save DC) (On Save: Target takes full damage but isn''t knocked Prone)'
  - 'Range: Normal weapon range'
---

# 천둥의 강타 (Thunderous Smite)

**천둥의 강타**는 [1레벨 방출술 주문](../spells.md)이다. 주문시전자는 공격할 때 근접 무기에 [천둥](../../core-rules/damage-types/thunder.md)이 울리게 해, 대상을 밀어내고 [넘어짐](../../conditions/prone.md) 상태로 만들 수 있다.

## 설명

공격할 때 근접 무기에서 천둥이 울려 대상을 3 m (10 ft) 밀어내고, [넘어짐](../../conditions/prone.md) 상태로 만들 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **명중 시 비용**: [추가 행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **피해: 2~12**: 일반 무기 피해+ 2d6 [천둥](../../core-rules/damage-types/thunder.md)
- **세부 정보**
  - 근접 무기 [명중 굴림](../../core-rules/attacks.md)
  - [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) (내성 성공 시: 대상은 피해를 전부 받지만 [넘어짐](../../conditions/prone.md) 상태가 되지 않는다)
  - 사거리: 일반 무기 사거리

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_Smite_Thunderous`

주문 플래그

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 넘어짐

**[넘어짐](../../conditions/prone.md)**

지속 시간: 1턴

[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 이동할 수 없고 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 취할 수 없으며, [근력](../../core-rules/abilities/strength.md)과 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처에 대한 공격은 그 크리처로부터 3 m (10 ft) 이내에서 이루어지면 [이점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처는 일어서는 데 [이동 속도](../../core-rules/resources.md)의 절반을 써야 한다.
- 넘어짐 상태가 되면 [집중](../../core-rules/concentration.md)이 즉시 끝난다.
- 크리처가 자기 턴에 넘어짐 상태가 되면 그 턴은 즉시 끝난다.

## 습득 방법

클래스:

- 클래스 레벨 2: [팔라딘](../../classes/paladin.md)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

아이템으로 부여:

- [불협화음](../../equipment/weapons/cacophony.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

## 비고

- 추가적인 작동 방식은 [강타](../other/smite.md) 문서를 참고.
- 대상은 넘어짐에 대한 내성 굴림에 실패한 경우에만 밀려난다.
- 대상을 강제로 이동시키는 대부분의 공격과 달리, 이 주문은 대상이 어디로 이동할지 보여 주는 궤적선을 표시하지 않는다.

## 버그

- 이 행동의 [1레벨 주문 슬롯](../spells.md) 버전은 코드상의 재정의 때문에 명예 모드에서 공격 애니메이션이 바뀐다.
- 코딩 오류 때문에, 명예 모드에서 캐릭터는 이 행동의 [2레벨 주문 슬롯](../spells.md) 버전을 두 개 받는다. 하나에는 DRS 변경 사항이 적용되어 있고 다른 하나에는 적용되어 있지 않다.
- [3레벨 주문 슬롯](../spells.md)이나 [4레벨 주문 슬롯](../spells.md)으로 상위 시전한 천둥의 강타는 밀쳐내기 효과에 낙하 피해를 더하지 않는다.
