---
id: phantasmal-killer
title_en: Phantasmal Killer
title_ko: 환영 살해자
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Phantasmal_Killer
source_revision: 441495
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Illusion spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Wisdom saving throws
- Actions
- Sources of Psychic damage
- Bugs
uids:
- Target_PhantasmalKiller
properties:
  Cost: Action + Level 4 Spell Slot
  'Damage: 4~40': 4d10 Psychic (Per turn)
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# 환영 살해자 (Phantasmal Killer)

**환영 살해자**는 [4레벨 환영술 주문](../spells.md)이다. 주문시전자가 크리처의 정신을 환영으로 일시적으로 괴롭혀 피해를 주고, 이동을 막고, 능력 판정과 명중 굴림에 불리점을 부여할 수 있게 해 준다.

## 설명

크리처가 가장 두려워하는 것의 환영으로 그 크리처를 괴롭힙니다. 대상은 턴마다 4d10 [정신](../../core-rules/damage-types/psychic.md) 피해를 받고, 이동할 수 없으며, [능력 판정](../../core-rules/abilities.md)과 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [4레벨 주문 슬롯](../spells.md)
- **피해: 4~40**: 4d10 [정신](../../core-rules/damage-types/psychic.md) (턴마다)
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 5레벨 이상으로 시전하면 레벨마다 턴당 1d10 [정신](../../core-rules/damage-types/psychic.md) 피해를 추가로 준다.

## 기술 정보

UID

`Target_PhantasmalKiller`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 환영 살해자

**[환영 살해자](https://bg3.wiki/wiki/Phantasmal_Killer_(condition))**

지속 시간: 10턴

[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 영향을 받는 개체는 최악의 악몽에 시달린다.

- 턴마다 4d10 [정신](../../core-rules/damage-types/psychic.md) 피해를 받고, 이동할 수 없으며, [능력 판정](../../core-rules/abilities.md)과 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받는다.

## 습득 방법

클래스:

- 클래스 레벨 7: [위저드](../../classes/wizard.md), [헥스블레이드](../../classes/subclasses/the-hexblade.md)

그 밖의 습득 방법:

- [4레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [환영 살해자 두루마리](https://bg3.wiki/wiki/Scroll_of_Phantasmal_Killer)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 이 능력은 [대항 매혹](../../features/actions/countercharm.md)이나 [불신자의 방패](https://bg3.wiki/wiki/Shield_of_the_Undevout)처럼 [공포](../../conditions/frightened.md)에 대한 [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)이나 [불리점](../../core-rules/advantage.md)을 주는 효과의 영향을 받지 않는다.

## 버그

- 환영 살해자의 피해를 적용하는 게임 내부 효과에는 [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) 플래그가 없다. 주문 자체에는 이 플래그가 있다. 그래서 예를 들어 반복되는 피해는 [매혹](../../conditions/charmed.md) 상태를 해제하지 않는다. 크리처에게 환영 살해자를 시전한 다음 매혹하면, 피해를 받는 동안에도 매혹 상태를 유지시킬 수 있다.
