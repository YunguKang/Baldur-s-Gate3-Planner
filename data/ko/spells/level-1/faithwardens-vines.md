---
id: faithwardens-vines
title_en: Faithwarden's Vines
title_ko: 신앙수호자의 덩굴
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Faithwarden's_Vines
source_revision: 381331
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Conjuration spells
- Actions
uids:
- Target_DEN_Entangle_Staff
properties:
  Cost: Action
  Details:
  - 'Range: 18 m (60 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Creates Area: Twisting Vines'
  - 'Recharge: Long rest'
  - Concentration
---

# 신앙수호자의 덩굴 (Faithwarden's Vines)

**신앙수호자의 덩굴**은 [1레벨 소환술 주문](../spells.md)이다. 이 주문으로 주문시전자는 마법의 덩굴을 불러내 사거리 안의 한 범위를 험지로 바꿀 수 있다. 이 범위 안에 서 있는 크리처는 [얽힘](../../conditions/entangled.md) 상태가 될 수 있고 절반의 속도로 이동한다. 효과는 드루이드의 1레벨 주문 [얽힘](entangle.md)과 같다.

## 설명

땅에서 덩굴이 돋아나 그곳을 [험지](../../conditions/difficult-terrain.md)로 바꾸고, 안에 있는 크리처를 [얽힘](../../conditions/entangled.md) 상태로 만들 수 있습니다.

얽힘 상태의 크리처는 이동할 수 없습니다. 아군이 돕기 행동을 사용해 덩굴을 뜯어내려 시도할 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 효과 범위: 3 m (10 ft) 반경
  - 범위 생성: 휘감는 덩굴
  - 재충전: [긴 휴식](../../core-rules/resting.md)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이득은 없다.

## 기술 정보

UID

`Target_DEN_Entangle_Staff`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 범위: 휘감는 덩굴

**[휘감는 덩굴](https://bg3.wiki/wiki/Twisting_Vines)**지속 시간: 10턴효과 범위: 3 m (10 ft) 반경 험지 - 이동 속도가 절반이 되고 크리처가 얽힘 상태가 될 수 있다. 얽힘 상태의 크리처는 이동할 수 없다. 유형: [지면 효과](../../core-rules/areas.md) 상태: 얽힘 **[얽힘](../../conditions/entangled.md)**지속 시간: 1턴[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) • 이동할 수 없다.<br>• 이 크리처에 대한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 얻고, 이 크리처의 명중 굴림과 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)은 [불리점](../../core-rules/advantage.md)을 받는다. 상태: 험지: 덩굴 **[험지: 덩굴](../../conditions/difficult-terrain-vines.md)**지속 시간: 지면 효과 위에 있는 동안 • [이동 속도](../../core-rules/resources.md)가 절반이 된다.

## 습득 방법

아이템으로 부여:

- [창백한 참나무](../../equipment/weapons/pale-oak.md) (재충전: [긴 휴식](../../core-rules/resting.md))
