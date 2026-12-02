---
id: create-water
title_en: Create Water
title_ko: 물 생성
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Create_Water
source_revision: 360058
source_lastmod: '2026-11-28T13:21:54Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Actions
uids:
- Target_CreateWater
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - 'Range: 9 m (30 ft)'
  - 'AoE: 4 m (13 ft) Radius'
  - 'Creates Area: Water'
---

# 물 생성 (Create Water)

**물 생성**은 [1레벨 변환술 주문](../spells.md)이다. 이 주문은 [물 생성 또는 파괴](create-or-destroy-water.md)의 변형으로, 주문시전자가 허공에서 비를 내려 물 지면 효과를 이루는 물 범위를 만들어 낼 수 있게 해 준다. 주문이 시전될 때 범위 안에 서 있는 크리처는 [젖음](../../conditions/wet.md) 상태가 된다.

## 설명

비를 불러옵니다. 노출된 불꽃을 끄고 [물](../../core-rules/surfaces/water-surface.md) 지면 효과를 만듭니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 9 m (30 ft)
  - 효과 범위: 4 m (13 ft) 반경
  - 범위 생성: 물

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 2레벨 이상으로 시전하면 1레벨을 넘는 주문 슬롯 레벨마다 물을 생성할 수 있는 범위가 2 m (7 ft)씩 늘어난다.

## 기술 정보

UID

`Target_CreateWater`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 상태: 젖음

**[젖음](../../conditions/wet.md)**

지속 시간: 3턴

- [연소](../../conditions/burning.md)와 [야생 마법: 연소](https://bg3.wiki/wiki/Wild_Magic:_Burning_(condition))에 [면역](../../core-rules/resistances.md).
- [화염](../../core-rules/damage-types/fire.md) 피해에 [저항](../../core-rules/resistances.md).
- [번개](../../core-rules/damage-types/lightning.md) 및 [냉기](../../core-rules/damage-types/cold.md) 피해에 [취약](../../core-rules/resistances.md).

## 범위: 물

**[물](../../core-rules/surfaces/water-surface.md)**효과 범위: 4 m (13 ft) 반경 보호되지 않은 불꽃을 끈다. 감전시키거나 얼릴 수 있다. 유형: [지면 효과](../../core-rules/areas.md)

## 습득 방법

이 주문은 다음 주문의 변형이다:<br>[물 생성 또는 파괴](create-or-destroy-water.md)

## 비고

- 효과 범위에 들어온 투명 상태의 캐릭터는 내성 굴림 없이 모습이 드러난다.
- 물 생성의 주문 영창은 *Pluo*("비")와 *Aqua pura*("깨끗한 물")이다.
- 전투 중이 아닌 숨은 캐릭터는 행동을 쓰지 않고 전투 중인 캐릭터에게 이 주문을 시전할 수 있다. 주문을 시전하면 숨은 상태가 풀리고 전투에 들어가게 될 가능성이 높지만, 이 물을 생성한 캐릭터는 주문을 시전하지 않은 것처럼 전투 첫 턴에 쓸 행동이 그대로 남아 있다.
