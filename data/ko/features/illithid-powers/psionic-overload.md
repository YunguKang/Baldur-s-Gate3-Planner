---
id: psionic-overload
title_en: Psionic Overload
title_ko: 초능력 과부하
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Psionic_Overload
source_revision: 296526
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Sources of Psychic damage
- Illithid Powers
uids:
- Shout_TAD_PsionicOverload
properties:
  Cost: Action
  'Damage: 2~8': 1d4 Psychic (Per attack) + 1d4 Psychic (Per turn to caster)
  Details:
  - 'Range: Self'
  - 'Recharge: Short rest'
  - 'Duration: 10 turns'
---

# 초능력 과부하 (Psionic Overload)

**초능력 과부하**는 행동이자 [일리시드 능력](https://bg3.wiki/wiki/Illithid_Power)이다. 시전자의 공격마다 1d4 [정신](../../core-rules/damage-types/psychic.md) 피해 보너스를 주는 대신, 시전자가 턴마다 1d4 [정신](../../core-rules/damage-types/psychic.md) 피해를 받는다. 10턴 동안 또는 전투가 끝날 때까지 지속된다.

## 설명

공격이 추가로 1d4 [정신](../../core-rules/damage-types/psychic.md) 피해를 주지만, 턴마다 1d4 [정신](../../core-rules/damage-types/psychic.md) 피해를 받습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 2~8**: 1d4 [정신](../../core-rules/damage-types/psychic.md) (공격마다)+ 1d4 [정신](../../core-rules/damage-types/psychic.md) (턴마다 시전자에게)
- **세부 정보**
  - 사거리: 자신
  - 재충전: [짧은 휴식](../../core-rules/resting.md)
  - 지속 시간: 10턴

## 기술 정보

UID

`Shout_TAD_PsionicOverload`

## 상태: 시냅스 힘 과부하

**[시냅스 힘 과부하](../../conditions/overloaded-with-synaptic-power-condition.md)**

지속 시간: 10턴

- 영향받은 개체는 공격으로 추가 1d4 [정신](../../core-rules/damage-types/psychic.md) 피해를 주지만, 턴마다 1d4 [정신](../../core-rules/damage-types/psychic.md) 피해도 받는다.

## 습득 방법

사용하는 크리처: [일리시드](../../races/mind-flayer.md), [반 일리시드](https://bg3.wiki/wiki/Partial-Illithid), [완전한 일리시드](https://bg3.wiki/wiki/Full-Illithid)

다른 습득 방법:

- [마인드 플레이어 기생충 표본](../../items/consumables/mind-flayer-parasite-specimen.md)으로 [일리시드 능력](illithid-powers.md) 기술 트리에서 해금
- 반 일리시드가 되면 자동으로 획득
- 완전한 일리시드가 되면 자동으로 획득

## 비고

- 추가 피해는 무기 공격, 비무장 타격, 명중 굴림 주문, 투척 공격 등 [명중 굴림](../../core-rules/attacks.md)을 쓰는 모든 행동에 더해진다. [섬뜩한 파동](../../spells/level-0/eldritch-blast.md)이나 [연타](../actions/flurry-of-blows.md)처럼 명중 굴림을 여러 번 하는 행동은 명중할 때마다 추가 피해를 얻는다.
- [마법 화살](../../spells/level-1/magic-missile.md)처럼 명중 굴림을 쓰지 않는 주문은 이 능력의 혜택을 받지 못한다.
- 라운드마다 받는 자가 피해는 집중이 필요한 주문을 쓰고 있다면 여전히 [집중](../../core-rules/concentration.md) 판정을 유발한다. 초능력 과부하와 함께 꼭 필요한 주문(예: [가속](../../spells/level-3/haste.md))을 쓰고 싶다면, 아군이 (초능력 과부하를 쓰는 캐릭터에게) 시전해 주는 편이 좋을 수 있다.
- 이 능력의 자가 피해는 시전자의 [성역](../../spells/level-1/sanctuary.md)을 깨뜨린다. 주문 설명에는 "다른 크리처"에게 피해를 주면 깨진다고 되어 있는데도 그렇다.
- 이 능력의 자가 피해에는 시전자에게 여러 피해 라이더가 붙을 수 있다. 초능력 과부하가 활성화된 동안 [번개 충전](../../conditions/lightning-charges.md)이나 [냉담한 빛의 반지](../../equipment/rings/callous-glow-ring.md)의 광휘 피해 같은 효과가 있으면, 이 능력의 사용자가 턴마다 상당한 피해를 받게 될 가능성이 높다.
