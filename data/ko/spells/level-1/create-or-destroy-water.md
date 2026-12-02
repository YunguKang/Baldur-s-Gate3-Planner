---
id: create-or-destroy-water
title_en: Create or Destroy Water
title_ko: 물 생성 또는 파괴
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Create_or_Destroy_Water
source_revision: 380463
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
- Target_CreateDestroyWater
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - 'Range: 9 m (30 ft)'
  - 'AoE: 4 m (13 ft) Radius'
---

# 물 생성 또는 파괴 (Create or Destroy Water)

**물 생성 또는 파괴**는 [1레벨 변환술 주문](../spells.md)이다. 주문시전자가 일정 범위에 물을 만들어 내거나 물(또는 물과 비슷한 지면 효과)을 없앨 수 있게 한다.

## 설명

비를 부르거나 물 기반 지면 효과를 없애는 것 중 하나를 선택한다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 9 m (30 ft)
  - 효과 범위: 반경 4 m (13 ft)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 2레벨 이상으로 시전하면, 1레벨을 넘는 주문 슬롯 레벨마다 시전자가 물을 만들거나 없앨 수 있는 범위가 2 m (7 ft)씩 늘어난다.

## 기술 정보

UID

`Target_CreateDestroyWater`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 변형

- [물 생성](create-water.md)
- [물 제거](https://bg3.wiki/wiki/Destroy_Water)

## 습득 방법

클래스:

- 클래스 레벨 1: [클레릭](../../classes/cleric.md), [드루이드](../../classes/druid.md)
- 클래스 레벨 2: [소환술 학파](../../classes/subclasses/conjuration-school.md) ([하급 소환술](../../features/actions/minor-conjuration-create-water.md))
- 클래스 레벨 6: [폭풍 술법](../../classes/subclasses/storm-sorcery.md) (폭풍 주문)

재주로 부여: [마법 입문자: 클레릭](../../features/passive/magic-initiate-cleric.md), [마법 입문자: 드루이드](../../features/passive/magic-initiate-druid.md)

아이템으로 부여:

- [비의 춤꾼](../../equipment/weapons/rain-dancer.md) (재충전: [짧은 휴식](../../core-rules/resting.md))
- [파도어머니의 로브](../../equipment/armour/wavemothers-robe.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

## 비고

- 물 생성은 [젖음](../../conditions/wet.md) 상태를 부여한다. [냉기](../../core-rules/damage-types/cold.md)와 [번개](../../core-rules/damage-types/lightning.md) 피해에 취약해진다 (피해 두 배).
- 물에 번개 주문을 시전하면 [감전](../../conditions/shocked.md) 상태가 된다. 반응을 잃고 일정 확률로 기절한다.
- 전기가 흐르는 물 + 화염 주문은 [감전된 증기](https://bg3.wiki/wiki/Electrified_Steam)를 만들며, 이는 감전과 젖음 상태를 초기화한다.
- 냉기 주문은 물/안개를 얼려 [얼음](../../core-rules/surfaces/ice.md) 지면 효과를 만든다. 이는 험지(이동 속도 절반)가 되며, 범위 안의 크리처는 민첩 내성 굴림에 성공하지 못하면 [넘어짐](../../conditions/prone.md) 상태가 될 수 있다. (예: 물 생성 + [수호의 문양](../level-3/glyph-of-warding.md)).
- [소환술 학파](../../classes/subclasses/conjuration-school.md) [위저드](../../classes/wizard.md)는 이 주문의 [물 생성](create-water.md) 변형만 얻는다. 이 변형은 [짧은 휴식](../../core-rules/resting.md)당 한 번만 시전할 수 있고 주문 슬롯을 소모하지 않는다.
- [비의 춤꾼](../../equipment/weapons/rain-dancer.md)은 이 주문의 [물 생성](create-water.md) 변형만 부여한다.
- 여러 출처에서 얻더라도 캐릭터는 물 생성 또는 파괴를 한 번에 *한* 버전만 가질 수 있다.
- 전투 밖에 있는 숨음 상태의 캐릭터는 전투 중인 캐릭터에게 이 주문의 [물 생성](create-water.md) 버전을 행동 소모 없이 시전할 수 있다. 주문을 시전하면 숨음이 풀리고 전투에 끌려 들어갈 가능성이 높지만, 물을 만든 캐릭터는 주문을 시전하지 않은 것처럼 전투 첫 턴에 쓸 행동이 그대로 남는다. [명예](../../core-rules/difficulty.md) 모드에서도 마찬가지다.
- 물 생성의 주문 영창은 **Pluo** (*"비"*)와 **Aqua pura** (*"깨끗한 물"*)다. 물 제거의 주문 영창은 **Aresce** (*"말라라"*)와 **Ares decimos** (*"열 배 더 마르게"*)다.
