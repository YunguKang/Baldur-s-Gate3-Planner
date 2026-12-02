---
id: blink
title_en: Blink
title_ko: 점멸
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Blink
source_revision: 328279
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Spells that can be transcribed
- Actions
- Bugs
uids:
- Shout_Blink
properties:
  Cost: Action + Level 3 Spell Slot
  Details: 'Range: Self'
---

# 점멸 (Blink)

**점멸**은 [3레벨 변환술 주문](../spells.md)이다. 주문시전자는 에테르 차원으로 이동해, 돌아올 때까지 공격받지도 보이지도 않게 된다.

## 설명

턴이 끝날 때 d20을 굴립니다. 11 이상이 나오면 에테르 차원으로 사라집니다. 그곳에 있는 동안에는 이 세계에서 피해를 받지도, 보이지도 않습니다.

사라졌을 때 이곳에 남은 당신의 모습은 당신이 돌아올 위치를 나타냅니다. 이 모습을 최대 6 m (20 ft)까지 순간이동시킬 수 있습니다.

전투 중에만 사용할 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **세부 정보**: 사거리: 자신

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Shout_Blink`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 점멸

**[점멸](https://bg3.wiki/wiki/Blink_(condition))**

지속 시간: 10턴

- 각 턴이 끝날 때, 영향을 받는 개체는 일정 확률로 [에테르계로 점멸함](https://bg3.wiki/wiki/Blinked_to_the_Ethereal_Plane) 상태가 되어 피해를 받지도, 보이지도, 영향을 받지도 않게 된다.

- [에테르 차원](https://forgottenrealms.fandom.com/wiki/Ethereal_Plane)에 있는 동안, 개체는 이동하거나 세계의 어떤 것과도 상호작용할 수 없다. 최대 6 m (20 ft)까지 순간이동하는 것만 선택할 수 있다. 전투가 끝나면 이 효과도 끝난다.

## 상태: 에테르계로 점멸함

**[에테르계로 점멸함](https://bg3.wiki/wiki/Blinked_to_the_Ethereal_Plane)**

지속 시간: 전투 종료 시까지

- 영향을 받는 개체는 [에테르 차원](https://forgottenrealms.fandom.com/wiki/Ethereal_Plane)에 있으며, 그곳에서는 피해를 받지도, 보이지도, 영향을 받지도 않는다.
- 에테르 차원에 있는 동안, 개체는 이동하거나 세계의 어떤 것과도 상호작용할 수 없다. 최대 6 m (20 ft)까지 순간이동하는 것은 선택할 수 있다.
- 각 턴이 끝날 때, 일정 확률로 물질계에 다시 나타난다. 전투가 끝나면 이 효과도 끝난다.

## 습득 방법

클래스:

- 클래스 레벨 5: [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [대요정](../../classes/subclasses/the-archfey.md), [헥스블레이드](../../classes/subclasses/the-hexblade.md)

아이템으로 부여:

- [점멸의 반지](../../equipment/rings/ring-of-blink.md) (재충전: [긴 휴식](../../core-rules/resting.md))

다른 습득 방법:

- [3레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [점멸 두루마리](https://bg3.wiki/wiki/Scroll_of_Blink)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 버그

- [집중](../../core-rules/concentration.md)을 깨는 functor를 의도적으로 무시하도록 되어 있는데도, StatusGroup 오류 때문에 사라질 때 집중이 깨진다.
- 에테르 차원으로 사라질 때, 장착한 아이템이 일시적으로 비활성화된다. 이 때문에 `OnRemoveFunctors`가 포함된 아이템의 기술적 상태([마코헤시키르](../../equipment/weapons/markoheshkir.md)가 사용하는 것 등)가 발동해, 해당 아이템이 제공하던 효과가 모두 제거된다.
