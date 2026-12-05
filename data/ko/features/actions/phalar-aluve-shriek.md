---
id: phalar-aluve-shriek
title_en: 'Phalar Aluve: Shriek'
title_ko: '팔라 알루브: 비명'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Phalar_Aluve:_Shriek
source_revision: 447845
source_lastmod: '2026-11-28T13:27:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Class actions
- Actions
- Sources of Thunder damage
- Bugs
uids:
- Shout_MAG_Harpers_SingingSword_Shriek
properties:
  Cost: Action
  'Damage: 1~4': 1d4 Thunder (Per damage instance)
  Details:
  - 'Range: Self'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Targets: All enemies in range'
  - 'Recharge: Short rest'
  - 'Duration: 5 turns'
---

# 팔라 알루브: 비명 (Phalar Aluve: Shriek)

**팔라 알루브: 비명**은 [팔라 알루브](../../equipment/weapons/phalar-aluve.md)가 부여하는 클래스 행동이다. [팔라 알루브: 선율](phalar-aluve-melody.md)의 변형이다. 검이 주변 적의 [내성 굴림](../../core-rules/saving-throws.md)과 [명중 굴림](../../core-rules/attacks.md)에 페널티를 주고, 적이 피해를 받을 때마다 추가 [천둥](../../core-rules/damage-types/thunder.md) 피해를 받게 한다.

## 설명

검이 비명을 지른다. 6 m (20 ft) 이내의 모든 적은 모든*[참고: 버그]* [내성 굴림](../../core-rules/saving-throws.md)에 **1d4** 페널티를 받는다. 영향을 받은 크리처는 1d4 [천둥](../../core-rules/damage-types/thunder.md)[DRS](../../core-rules/damage-mechanics.md) 피해를 추가로 받는다.

검을 장착 해제하면 비명이 멈춘다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 1~4**: 1d4 [천둥](../../core-rules/damage-types/thunder.md) (피해 인스턴스마다)
- **세부 정보**
  - 사거리: 자신
  - 효과 범위: 6 m (20 ft) 반경
  - 대상: 사거리 내의 모든 적
  - 재충전: [짧은 휴식](../../core-rules/resting.md)
  - 지속 시간: 5턴

## 기술 정보

UID

`Shout_MAG_Harpers_SingingSword_Shriek`

주문 플래그

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## 상태: 노래하는 검: 비명 지르는 중

**[노래하는 검: 비명 지르는 중](../../conditions/singing-sword-shrieking.md)**

지속 시간: 5턴

- 6 m (20 ft) 이내의 적은 모든*[[참고: 버그](../../conditions/singing-sword-shrieking.md)]* [내성 굴림](../../core-rules/saving-throws.md)과 [명중 굴림](../../core-rules/attacks.md)에 **1d4** 페널티를 받고 1d4 [천둥](../../core-rules/damage-types/thunder.md) 피해를 추가로 받는다.

## 습득 방법

부여하는 아이템:

- [팔라 알루브](../../equipment/weapons/phalar-aluve.md)

이 주문은 다음 주문의 변형이다:<br>[팔라 알루브: 선율](phalar-aluve-melody.md)

## 비고

- *노래하는 검: 비명 지르는 중* 상태는 팔라 알루브를 든 캐릭터에게 적용된다.
- *노래하는 검: 비명* 상태는 효과 범위 내의 적에게 적용된다.
- 게임 내 설명이 암시하는 것과 달리, 추가 천둥 피해는 오라 안의 대상이 어떤 출처에서든 *어떤* 피해를 받아도 발동한다(팔라 알루브의 무기 공격에 한정되지 않으며, 직접적인 파티원이 준 피해에 한정되지도 않는다). 여러 번 명중하는 효과([마법 화살](../../spells/level-1/magic-missile.md) 등)는 천둥 피해를 여러 번 발동시킨다.
- 1d4 [천둥](../../core-rules/damage-types/thunder.md) 피해는 [폭풍 후예의 힘의 모자](../../equipment/headwear/hat-of-storm-scions-power.md), [호전적인 하늘의 장갑](../../equipment/handwear/gloves-of-belligerent-skies.md), [예언: 우레 같은 박수](../../conditions/prophecy-thunderous-applause.md)처럼 천둥 피해를 요구하는 아이템이나 효과를 발동시키지 않는다. 피해를 유발한 캐릭터가 해당 아이템/효과를 가지고 있든, 그 캐릭터가 팔라 알루브: 비명을 발동한 캐릭터이든 마찬가지다. 적이 받는 천둥 피해가 공격자에게서 나오는 것이 아니라 적*에게* 걸린 지속 효과에서 나오기 때문이며, 그러한 아이템이나 효과를 발동하려면 피해가 공격자에게서 나와야 한다.
  - 이 효과는 *명예* 난이도에서 변경되어 예상대로 작동한다.

## 버그

- 설명과 달리 비명은 영향을 받은 대상의 모든 내성 굴림*과* 명중 굴림에 영향을 준다.
