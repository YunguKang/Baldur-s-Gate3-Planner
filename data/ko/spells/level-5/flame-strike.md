---
id: flame-strike
title_en: Flame Strike
title_ko: 화염 강타
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-5
source_url: https://bg3.wiki/wiki/Flame_Strike
source_revision: 391261
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Dexterity saving throws
- Actions
- Sources of Fire damage
- Sources of Radiant damage
uids:
- Target_FlameStrike
properties:
  Cost: Action + Level 5 Spell Slot
  'Damage: 10~60': 5d6 Fire + 5d6 Radiant
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 3 m (10 ft) Radius'
---

# 화염 강타 (Flame Strike)

**화염 강타**는 [5레벨 방출술 주문](../spells.md)이다. 시전자가 선택한 위치에 신성한 불기둥을 만들어 5d6 [화염](../../core-rules/damage-types/fire.md) 피해와 5d6 [광휘](../../core-rules/damage-types/radiant.md) 피해를 줄 수 있게 해 준다.

## 설명

모욕당한 천사들의 분노처럼 하늘에서 신성한 불기둥이 포효하며 내리꽂히게 합니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [5레벨 주문 슬롯](../spells.md)
- **피해: 10~60**: 5d6 [화염](../../core-rules/damage-types/fire.md)+ 5d6 [광휘](../../core-rules/damage-types/radiant.md)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 18 m (60 ft)
  - 효과 범위: 3 m (10 ft) 반경

## 상위 레벨에서

5레벨을 넘는 주문 슬롯 레벨마다 1d6 [화염](../../core-rules/damage-types/fire.md) 피해와 1d6 [광휘](../../core-rules/damage-types/radiant.md) 피해를 추가로 준다.

## 기술 정보

UID

`Target_FlameStrike`

주문 플래그

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 습득 방법

클래스:

- 클래스 레벨 9: [클레릭](../../classes/cleric.md), [악마](../../classes/subclasses/the-fiend.md), [빛 권역](../../classes/subclasses/light-domain.md) (권역 주문), [전쟁 권역](../../classes/subclasses/war-domain.md) (권역 주문)

## 비고

- 화염 강타는 비슷한 주문인 [화염구](../level-3/fireball.md)와 자주 비교된다.
  - 5레벨 주문 슬롯으로 시전하면 둘 다 10d6 피해를 주지만, 화염 강타는 피해 유형이 섞여 있어 대체로 약간 유리하다. 화염 피해에는 저항이 있는 경우가 많지만 광휘 피해에는 드물기 때문이다.
  - 이와 관련해, 화염 강타는 영향을 받은 대상에게 피해 유형별로 하나씩 별개의 피해를 두 번 입힌다. 여기에는 집중 중인 모든 대상이 [집중 유지를 위한 내성 굴림](../../core-rules/concentration.md)을 각각 두 번씩 굴리게 만드는 등 여러 규칙상 이점이 있다.
  - 화염구는 시전자와 대상 사이에 화염구가 날아갈 직선 궤적이 필요하지만, 화염 강타는 시전자가 대상 위치를 볼 수만 있으면 사거리 안에서 사용할 수 있다.
  - 화염구의 효과 범위는 화염 강타보다 약 69% 넓다.
  - 시전자가 더 높은 레벨의 주문 슬롯을 쓸 수 없거나 쓰고 싶지 않다면 화염구는 3레벨이나 4레벨로 시전할 수 있다.
- D&D 5e에서 화염 강타는 5레벨에서 4d6 화염 피해와 4d6 광휘 피해만 주며, 상위 시전을 해도 두 피해 유형 모두가 아니라 한쪽만 1d6 늘어난다.
- 화염 강타의 주문 영창은 *Torrē*로, "말려라/그을려라/태워라"라는 뜻의 라틴어 명령형이다.
