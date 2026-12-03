---
id: vampiric-swarm
title_en: Vampiric Swarm
title_ko: 흡혈 무리
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/level-6
source_url: https://bg3.wiki/wiki/Vampiric_Swarm
source_revision: 424581
source_lastmod: '2026-11-28T13:27:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Spells
- Level 6 Spells
- Conjuration spells
- Dexterity saving throws
- Sources of Piercing damage
- Bugs
- Actions that push or pull
- Reactions
- Legendary actions
uids:
- Zone_LOW_Cazador_BatSwarm_Huge
- Zone_LOW_Cazador_BatSwarm_Large
- Zone_LOW_Cazador_BatSwarm
properties:
  Details:
  - DEX Save
  - 'Range: 10 m (33 ft)'
  - 'AoE: 5 m (17 ft) Line'
  - 'Pushes: 7 m (23 ft)'
---

# 흡혈 무리 (Vampiric Swarm)

이 문서는 [명예 모드](https://bg3.wiki/wiki/Honour_mode) 전용 콘텐츠를 다룬다.

**흡혈 무리**는 [6레벨 소환술 주문](https://bg3.wiki/wiki/Spells)이다. 명예 모드에서 [카사도르](https://bg3.wiki/wiki/Cazador)가 사용할 수 있는 전설적 반응으로 시전된다. 파티원은 배울 수 없다.

## 설명

흡혈 박쥐 무리를 불러냅니다. 대상은 뒤로 7 m (23 ft) 밀려나며 [무리에 뒤덮임](https://bg3.wiki/wiki/Swarmed) 상태가 될 수 있습니다.

## 속성

피해: 12~14412d12 [관통](https://bg3.wiki/wiki/Piercing)

- **세부 정보**
  - [민첩](https://bg3.wiki/wiki/Dexterity) [내성 굴림](https://bg3.wiki/wiki/Saving_throws)
  - 사거리: 10 m (33 ft)
  - 효과 범위: 5 m (17 ft) 직선
  - 밀어냄: 7 m (23 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UIDs

`Zone_LOW_Cazador_BatSwarm_Huge`

원천이 6개 또는 7개일 때 사용할 수 있는 버전

`Zone_LOW_Cazador_BatSwarm_Large`

원천이 3개, 4개 또는 5개일 때 사용할 수 있는 버전

`Zone_LOW_Cazador_BatSwarm`

원천이 1개 또는 2개일 때 사용할 수 있는 버전

주문 플래그

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 무리에 뒤덮임

**[무리에 뒤덮임](https://bg3.wiki/wiki/Swarmed)**

지속 시간: 2턴

- 영향을 받는 개체는 관통 피해에 [취약](https://bg3.wiki/wiki/Vulnerable)해지고 매 턴 4d8 [관통](https://bg3.wiki/wiki/Piercing) 피해를 받는다. 개체가 **무리에 뒤덮임** 상태인 동안 카사도르는 매 턴 [생명력](https://bg3.wiki/wiki/Hit_points)을 4d8 회복한다.

## 습득 방법

특성으로 부여:

- [전설적 행동: 흡혈 무리](https://bg3.wiki/wiki/Legendary_Action:_Vampiric_Swarm)

사용하는 크리처: [카사도르](https://bg3.wiki/wiki/Cazador)

## 비고

- 카사도르는 의식을 시작한 뒤에만 이 주문을 사용할 수 있다. 이 주문을 발동시키는 구역은 카사도르 주위의 음영 처리된 붉은 원으로 표시된다.
  - [숨기](https://bg3.wiki/wiki/Hiding) 상태로 이 구역에 들어가면 주문이 발동하지 않는다.
- 이 주문에 맞은 카사도르의 아군도 3 m (10 ft) 밀려나지만 피해는 받지 않는다.
- 이 주문의 효과는 카사도르가 활성화해 둔 [의식의 원천](https://bg3.wiki/wiki/Ritual_Sources) 수에 따라 달라진다:
  - 원천이 6개 또는 7개 활성화되어 있으면, 적이 카사도르로부터 10 m (33 ft) 이내로 들어올 때 12d12 [관통](https://bg3.wiki/wiki/Piercing) 피해를 준다. 적은 7 m (23 ft), 아군은 3 m (10 ft) 밀려난다.
  - 원천이 3개, 4개 또는 5개 활성화되어 있으면, 적이 카사도르로부터 8 m (27 ft) 이내로 들어올 때 10d12 [관통](https://bg3.wiki/wiki/Piercing) 피해를 준다. 적은 5 m (17 ft), 아군은 2 m (7 ft) 밀려난다.
  - 원천이 1개 또는 2개 활성화되어 있으면, 적이 카사도르로부터 6 m (20 ft) 이내로 들어올 때 8d12 [관통](https://bg3.wiki/wiki/Piercing) 피해를 준다. 적은 3 m (10 ft), 아군은 1 m (3 ft) 밀려난다.
  - 활성화된 원천이 없으면 카사도르는 이 주문을 잃는다.
    - 카사도르가 원천을 모두 잃어도, 주문이 발동되기 전까지는 가장 약한 버전을 계속 사용할 수 있다. 마찬가지로 카사도르가 원천을 얻어도 다음 라운드가 시작될 때까지는 이 주문을 다시 얻지 못한다.
- 카사도르는 주문을 발동시키는 적에 대한 시야가 없어도 된다. 다만 전장의 기둥 모양 물체 같은 환경 오브젝트는 주문의 경로를 막는다.

## 버그

- 이 주문은 엄밀히는 음성 구성요소가 필요한데도 [침묵](https://bg3.wiki/wiki/Silenced)은 카사도르의 시전을 막지 못한다.
- 툴팁에는 크리처가 카사도르로부터 10 m (33 ft) 이내로 들어올 때 반응으로 이 주문을 시전할 수 있다고 적혀 있지만, 카사도르에게 임의의 상태가 적용될 때도 발동될 수 있다. 특히 의식의 원천 원에 올라서거나 벗어나면 이 반응이 발동될 수 있는데, 그렇게 하면 현재 사용 가능한 의식의 원천 원의 수에 해당하는 새 [의식의 원천](https://bg3.wiki/wiki/Ritual_Sources) 상태가 적용되기 때문이다. 예시 참조
