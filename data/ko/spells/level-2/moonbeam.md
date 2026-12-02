---
id: moonbeam
title_en: Moonbeam
title_ko: 달빛 광선
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Moonbeam
source_revision: 421069
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Constitution saving throws
- Actions
- Sources of Radiant damage
- Bugs
- Recastable spells
uids:
- Target_Moonbeam
properties:
  Cost: Action + Level 2 Spell Slot
  'Damage: 2~20': 2d10 Radiant (Per turn)
  Details:
  - 'CON Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 1 m (3 ft) Radius'
  - 'Creates Area: Moonbeam'
  - Concentration
---

# 달빛 광선 (Moonbeam)

**달빛 광선**은 [2레벨 방출술 주문](../spells.md)이다. 주문시전자가 달빛 광선을 내려, 광선에 들어오거나 그 안에서 턴을 시작하는 모든 크리처에게 광휘 피해를 준다.

## 설명

빛의 광선을 내려, 광선에 들어오거나 빛 속에서 턴을 시작하는 모든 크리처에게 피해를 준다. [행동](../../core-rules/resources.md)을 사용해 광선을 18 m (60 ft) 옮길 수 있다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **피해: 2~20**: 2d10 [광휘](../../core-rules/damage-types/radiant.md) (턴마다)
- **세부 정보**
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 그래도 절반의 피해를 받는다.)
  - 사거리: 18 m (60 ft)
  - 효과 범위: 반경 1 m (3 ft)
  - 범위 생성: 달빛 광선
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 3레벨 이상으로 시전하면 2레벨을 넘는 주문 슬롯 레벨마다 피해가 1d10 [광휘](../../core-rules/damage-types/radiant.md)만큼 증가한다.

## 기술 정보

UID

`Target_Moonbeam`

주문 플래그

CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 부여:

- [달빛 광선 이동](https://bg3.wiki/wiki/Move_Moonbeam)

## 범위: 달빛 광선

**[달빛 광선](https://bg3.wiki/wiki/Moonbeam_(area))**지속 시간: 10턴효과 범위: 반경 1 m (3 ft) 유형: [소환됨](../../core-rules/areas.md) 상태: 달빛 광선 (오라) **[달빛 광선](https://bg3.wiki/wiki/Moonbeam_(aura))**[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) • 이 은빛 광선에 들어오거나 빛 속에서 턴을 시작하는 모든 크리처를 유령 같은 불꽃이 휘감는다. 2d10 [광휘](../../core-rules/damage-types/radiant.md) 피해를 준다. 내성 굴림에 성공해도 대상은 절반의 피해를 받는다.

## 습득 방법

클래스:

- 클래스 레벨 3: [드루이드](../../classes/druid.md)
- 클래스 레벨 5: [선조의 맹세](../../classes/subclasses/oath-of-the-ancients.md) (맹세 주문)

아이템으로 부여:

- [셀루네의 밤의 창](../../equipment/weapons/selunes-spear-of-night.md) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다. [달빛 광선 두루마리](https://bg3.wiki/wiki/Scroll_of_Moonbeam)는 게임에서 완전히 삭제되었다.

## 비고

- 달빛 광선은 시전자와 별개인 소환된 개체로 취급된다. 그 결과는 다음과 같다.
  - 달빛 광선이나 [달빛 광선 이동](https://bg3.wiki/wiki/Move_Moonbeam)을 시전해도, 피해를 실제로 주더라도 [성역](../level-1/sanctuary.md)이 깨지지 않는다.
  - [광휘의 응수](https://bg3.wiki/wiki/Radiant_Retort)는 광선 자체를 대상으로 삼으므로 시전자는 피해를 입지 않는다. 달빛 광선에는 실제 생명력이 없으므로 광선도 피해를 입지 않는다.
  - [광휘 구체 장갑](https://bg3.wiki/wiki/Radiating_Orb_Gloves)이나 [광휘 충격파](../../features/passive/radiating-shockwave.md) 같은 지속 효과는 달빛 광선으로 발동하지 않는다.
- 패치 6부터, [그림자 저주를 받은 땅](../../locations/shadow-cursed-lands.md)의 오염된 구역에 달빛 광선을 시전하면 시전자가 주문에 대한 [집중](../../core-rules/concentration.md)을 잃어 주문이 해제되지만, 피해는 그대로 들어간다.
- [달빛 광선 이동](https://bg3.wiki/wiki/Move_Moonbeam)은 "부여된" 주문이다. *부여된* 주문은 원래 주문을 시전한 뒤 시전자에게 주어지며, [집중](../../core-rules/concentration.md)이 깨지지 않는 한 주문 슬롯을 더 쓰지 않고 다시 시전할 수 있다. 이런 부여된 주문은 시전자의 습득한 주문 목록(즉 게임 내 주문책 아이콘)과 직접 연결되어 있지 않다. 따라서 멀티클래스 상태에서 부여된 주문을 시전하면, 이후의 재시전(여기서는 [달빛 광선 이동](https://bg3.wiki/wiki/Move_Moonbeam))은 달빛 광선을 처음 시전할 때 쓴 주문 시전 수정치가 아니라 가장 최근에 얻은 주문 시전 클래스의 주문 시전 수정치를 사용한다. 이 경우 주문 내성 난이도가 예상보다 낮아질 수 있다.
- 달빛 광선의 영창은 **Ex Textura**로, 라틴어로 *"위브로부터"*라는 뜻이다.

## 버그

- 방출술 주문인데도 달빛 광선은 [주문 조형](../../features/passive/sculpt-spells.md)과 상호작용하지 않는다.
