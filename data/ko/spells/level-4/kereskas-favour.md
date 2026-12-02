---
id: kereskas-favour
title_en: Kereska's Favour
title_ko: 케레스카의 호의
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Kereska's_Favour
source_revision: 445732
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Evocation spells
- Actions
- Unique Spells
- Sources of Fire damage
- Sources of Poison damage
- Sources of Lightning damage
- Sources of Cold damage
- Sources of Thunder damage
- Sources of Acid damage
uids:
- Shout_MAG_TheChromatic_ChromaticAttunement
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Recharge: Short rest'
---

# 케레스카의 호의 (Kereska's Favour)

**케레스카의 호의**는 [4레벨 방출술 주문](../spells.md)이다. [마코헤시키르](../../equipment/weapons/markoheshkir.md)가 부여하며, 시전자가 자신에게 한 가지 원소를 불어넣어 그 원소와 관련된 저항과 주문을 얻게 한다.

## 설명

용의 여신 케레스카에게서 비롯된 원소 에너지를 자신에게 불어넣습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 자신
  - 재충전: [짧은 휴식](../../core-rules/resting.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Shout_MAG_TheChromatic_ChromaticAttunement`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), Wildshape

## 변형

- [파멸의 화살](https://bg3.wiki/wiki/Bolts_of_Doom)
- [뼈를 뒤흔드는 천둥](https://bg3.wiki/wiki/Bone-shaking_Thunder)
- [비소보다 치명적인](https://bg3.wiki/wiki/Deadlier_than_Arsenic)
- [분노의 불꽃](https://bg3.wiki/wiki/Flame_of_Wrath)
- [어두운 겨울의 서리](https://bg3.wiki/wiki/Frost_of_Dark_Winter)
- [지글거리는 대재앙](https://bg3.wiki/wiki/Sizzling_Cataclysm)

## 습득 방법

아이템으로 부여:

- [마코헤시키르](../../equipment/weapons/markoheshkir.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

## 비고

- 원소 피해 유형마다 이 주문의 변형이 하나씩 있다. 각 변형은 해당 원소 피해를 사용자의 [숙련 보너스](../../core-rules/proficiency.md)만큼 높이고, 짧은 휴식마다 한 번씩 주문 슬롯 없이 시전할 수 있는 주문 두 개를 부여한다. 변형별 내용은 아래와 같다.

[파멸의 화살](https://bg3.wiki/wiki/Bolts_of_Doom)

- [번개](../../core-rules/damage-types/lightning.md) 피해 증가
- 주문이 [번개 충전](../../conditions/lightning-charges.md)을 생성
- [번개 줄기](../level-3/lightning-bolt.md) 부여 (3레벨 주문으로)
- [연쇄 번개](../level-6/chain-lightning.md) 부여 (6레벨 주문으로)

[뼈를 뒤흔드는 천둥](https://bg3.wiki/wiki/Bone-shaking_Thunder)

- [천둥](../../core-rules/damage-types/thunder.md) 피해 증가
- 주문이 [반향](../../conditions/reverberation.md)을 부여
- [분쇄](../level-2/shatter.md) 부여 (5레벨 주문으로)
- [파괴의 파도](../level-5/destructive-wave.md) 부여 (5레벨 주문으로)

[비소보다 치명적인](https://bg3.wiki/wiki/Deadlier_than_Arsenic)

- [독](../../core-rules/damage-types/poison.md) 피해 증가
- 주문이 [중독](../../conditions/poisoned.md)을 부여
- [질병 광선](../level-1/ray-of-sickness.md) 부여 (1레벨 주문으로)
- [죽음의 구름](../level-5/cloudkill.md) 부여 (5레벨 주문으로)

[분노의 불꽃](https://bg3.wiki/wiki/Flame_of_Wrath)

- [화염](../../core-rules/damage-types/fire.md) 피해 증가
- 주문이 [열기](../../conditions/heat.md)를 생성
- [화염구](../level-3/fireball.md) 부여 (3레벨 주문으로)
- [화염 벽](wall-of-fire.md) 부여 (4레벨 주문으로)

[어두운 겨울의 서리](https://bg3.wiki/wiki/Frost_of_Dark_Winter)

- [냉기](../../core-rules/damage-types/cold.md) 피해 증가
- 주문이 [서리](../../conditions/encrusted-with-frost.md)를 부여
- [얼음 폭풍](ice-storm.md) 부여 (4레벨 주문으로)
- [냉기 원뿔](../level-5/cone-of-cold.md) 부여 (5레벨 주문으로)

[지글거리는 대재앙](https://bg3.wiki/wiki/Sizzling_Cataclysm)

- [산성](../../core-rules/damage-types/acid.md) 피해 증가
- 주문이 [유독 연기](https://bg3.wiki/wiki/Noxious_Fumes_(acid,_condition))를 부여
- [멜프의 산성 화살](../level-2/melfs-acid-arrow.md) 부여 (2레벨 주문으로)
- [하다르의 굶주림](../level-3/hunger-of-hadar.md) 부여 (5레벨 주문으로)[1]

- 이 주문들이 부여하는 상태는 중첩되지 않는다. 짧은 휴식을 취한 뒤 새 변형을 시전하면 이전 상태는 대체된다.
- 주문 효과를 유지하려면 사용자가 마코헤시키르를 계속 장착하고 있어야 한다. 지팡이를 해제하면 활성화된 케레스카의 호의 효과도 사라진다. 예를 들어 [변신 생물](../../features/actions/shapechanger.md)을 사용할 때 아이템이 일시적으로 해제되는 경우도 여기에 포함된다.
