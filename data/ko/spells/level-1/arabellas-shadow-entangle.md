---
id: arabellas-shadow-entangle
title_en: Arabella's Shadow Entangle
title_ko: 아라벨라의 그림자 얽힘
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Arabella's_Shadow_Entangle
source_revision: 401647
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Conjuration spells
- Strength saving throws
- Actions
- Bugs
uids:
- Target_TWN_ArabellaPowers_ShadowEnsnare
properties:
  Cost: Action
  Details:
  - STR Save
  - 'Range: 18 m (60 ft)'
  - 'Targets: Shadow or Undead creatures'
  - 'Creates Area: Twisting Vines'
---

# 아라벨라의 그림자 얽힘 (Arabella's Shadow Entangle)

**아라벨라의 그림자 얽힘**은 [1레벨 소환술 주문](../spells.md)이다. 캐릭터가 [언데드](../../races/undead.md)와 [그림자](../../races/shadow.md) 크리처를 얽어맬 수 있게 해 준다.

## 설명

그림자와 언데드 크리처에게 시전해 [얽힘](../../conditions/entangled.md) 상태로 만듭니다.

얽어매는 지면 효과는 그 위를 지나가는 모든 크리처에게 영향을 줄 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)
  - 대상: [그림자](../../races/shadow.md) 또는 [언데드](../../races/undead.md) 크리처
  - 범위 생성: 휘감는 덩굴

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_TWN_ArabellaPowers_ShadowEnsnare`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 범위: 휘감는 덩굴

**[휘감는 덩굴](https://bg3.wiki/wiki/Twisting_Vines)** 지속 시간: 10턴 효과 범위: 반경 3 m (10 ft) 험지 - 이동 속도가 절반이 되고 크리처가 얽힘 상태가 될 수 있습니다. 얽힌 크리처는 이동할 수 없습니다. 유형: [지면 효과](../../core-rules/areas.md) 상태: 얽힘 **[얽힘](../../conditions/entangled.md)** 지속 시간: 1턴 [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) • 이동할 수 없다.<br>• 이 크리처에 대한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 얻고, 이 크리처의 명중 굴림과 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)은 [불리점](../../core-rules/advantage.md)을 받는다. 상태: 험지: 덩굴 **[험지: 덩굴](../../conditions/difficult-terrain-vines.md)** 지속 시간: 지면 효과 위에 있는 동안 • [이동 속도](../../core-rules/resources.md) 절반.

## 습득 방법

그 밖의 습득 방법:

- [아라벨라](../../creatures/arabella.md)와 [티플링 난민](../../lore/tiefling-refugees.md)을 구한 뒤, [그림자 저주를 받은 땅](../../locations/shadow-cursed-lands.md)에서 아라벨라를 만나 야영지에 머물게 해 주기로 하고, [아라벨라의 부모 찾기](../../quests/find-arabellas-parents.md) 퀘스트 중에 부모의 운명을 알려 준다.
- 이 주문은 아라벨라와 위더스가 나오는 해당 컷신을 발생시킨 파티원에게 부여된다.

## 버그

- 이 주문의 툴팁에는 긴 휴식 전까지 [위브에 묶인 덩굴](https://bg3.wiki/wiki/Weavebound_Vines)을 건다고 적혀 있지만, 실제로는 [얽힘](entangle.md)과 똑같이 작동한다.
