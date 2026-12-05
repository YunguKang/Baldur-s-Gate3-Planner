---
id: throw
title_en: Throw
title_ko: 던지기
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Throw
source_revision: 428492
source_lastmod: '2026-11-29T20:06:05Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Ranged unarmed attacks
- Actions
- Bugs
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Ranged Unarmed Attack Roll
  - 'Range: 18 m (60 ft)'
---

# 던지기 (Throw)

**던지기**는 특정 [무기](../../equipment/weapons/weapons.md), [소모품](../../items/consumables/consumables.md), 환경 오브젝트, 심지어 다른 크리처까지 던질 수 있게 하는 공통 [행동](../../core-rules/resources.md)이다.

## 설명

월드나 소지품에 있는 캐릭터 또는 아이템을 던진다.

[근력](../../core-rules/abilities/strength.md)에 따라 던질 수 있는 무게가 달라진다. 무거운 아이템일수록 더 큰 피해를 준다.

[투척](../../equipment/weapon-properties/thrown.md) 속성이 있는 무기의 피해는 그 무기의 근접 피해와 같다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해**: 일반 무기 피해
- **세부 정보**
  - 원거리 비무장 [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 18 m (60 ft)

사거리는 물체의 무게에 따라 달라진다(아래 참고). 땅에 있는 물체를 집어 드는 사거리는 효과 범위: 1 m (3 ft) 반경이다

- 피해:
  - [투척](../../equipment/weapon-properties/thrown.md) 속성이 있는 무기는 피해와 피해 유형이 그 무기의 근접 피해와 같다.
  - 그 밖의 물체와 크리처는 던지는 물체의 무게[1]에 따라 피해가 정해진다:
    - 가벼운 물체, 무게: 10 kg (20 lb) 미만:<br>1 [타격](../../core-rules/damage-types/bludgeoning.md) 피해
    - 중간 무게 물체, 무게: 10 kg (20 lb) - 50 kg / 100 lb:<br>1d4 [타격](../../core-rules/damage-types/bludgeoning.md) 피해
    - 무거운 물체, 무게: 50 kg (100 lb) 초과:<br>2d4 [타격](../../core-rules/damage-types/bludgeoning.md) 피해
- 던진 물체나 크리처가 대상 무게의 절반을 넘으면, 대상은 2 m (7 ft) 밀려난다.[1]
- 던진 물체나 크리처가 대상보다 무거우면, 대상은 [넘어짐](../../conditions/prone.md) 상태가 된다(내성 굴림 *없음*).[1]
- 던져진 크리처는 항상 [넘어짐](../../conditions/prone.md) 상태로 떨어진다(내성 굴림 *없음*).
- 크리처를 던지려면 [운동](../../core-rules/skills/athletics.md) 판정에 성공해야 한다. 난이도는 [크리처를 밀칠 때](shove.md)와 같지만, 숨음 상태여도 판정에 이점을 받지 않는다.

## 사거리

던지기 공격의 사거리는 다음 공식에 따라 물체의 무게(킬로그램)와 던지는 자의 근력 능력치로 정해진다:[2]

round(3+15⋅15⋅Strength2−Weight2⋅Weight)

공식의 결과가 3미터보다 낮으면 3미터로, 18미터보다 높으면 18미터로 조정된다.

## 상태: 넘어짐

**[넘어짐](../../conditions/prone.md)**

지속 시간: 1턴

- 이동할 수 없고 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 사용할 수 없으며, [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처에 대한 공격은 그 크리처에게서 3 m (10 ft) 이내에서 이루어지면 [이점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처는 일어서는 데 [이동 속도](../../core-rules/resources.md)의 절반을 써야 한다.
- 넘어짐 상태가 되면 [집중](../../core-rules/concentration.md)이 즉시 끝난다.
- 크리처가 자신의 턴에 넘어짐 상태가 되면, 그 턴은 즉시 끝난다.

## 비고

- 던지기는 게임 코드에 명시적으로 정의된 행동이며, 상호작용하는 대상이 빠짐없이 목록으로 정해져 있다. 던지기는 [투척](../../equipment/weapon-properties/thrown.md) 무기와 함께 쓸 때에도 무기 공격과 구분되는 별개의 행동 유형이다. [무기 행동](weapon-actions.md)은 무기 공격에 작동하도록 명시적으로 정의되어 있으므로 던지기와 함께 쓸 수 없다. 여기서 비롯되는 또 하나의 중요한 결과로, 던진 무기는 아래에 언급한 것을 제외하면 대부분의 '명중 시' 지속 효과를 발동시키지 않는다. 또한 던진 무기는 고유한 추가 피해(예: [빛나는 두개골 분쇄기](../../equipment/weapons/shining-staver-of-skulls.md)의 1d4 [광휘](../../core-rules/damage-types/radiant.md) 피해)나 [도포제](../../items/consumables/coatings.md) 또는 [담그기](dip.md)로 얻은 피해를 적용하지 않는다.
  - 다음 상호작용은 던지기에 작동하도록 명시적으로 코딩되어 있다:
    - [투척의 신발](../../equipment/footwear/slinging-shoes.md)은 던질 때 빗나가더라도 2d4의 [정신](../../core-rules/damage-types/psychic.md) 피해를 추가로 준다.
    - [니룰나](../../equipment/weapons/nyrulna.md)는 던질 때 빗나가더라도 6 m (20 ft) 범위의 폭발로 3d4의 [천둥](../../core-rules/damage-types/thunder.md) 피해를 준다.
    - [번개 찌르개](../../equipment/weapons/lightning-jabber.md)는 던질 때 빗나가더라도 1d4의 [번개](../../core-rules/damage-types/lightning.md) 피해를 추가로 준다.
    - [부](../../creatures/boo.md)는 던졌을 때 [난이도](../../core-rules/dice-rolls.md) 15의 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 실패한 대상을 [실명](../../conditions/blinded.md)시킬 수 있다. 다만 지속 시간은 전투 한 라운드에 못 미치며, 실명 상태가 된 대상의 [턴](../../core-rules/turn-based-mode.md)이 시작될 때 끝난다.
    - [드워프](../../races/dwarf.md)가 [드워프 투척 망치](../../equipment/weapons/dwarven-thrower.md)를 던지면 중형 [크기](../../core-rules/creature-size.md) 이하의 대상에게 1d8의 [타격](../../core-rules/damage-types/bludgeoning.md) 피해를 추가로 준다. 중형보다 큰 대상에게는 이 피해가 2d8 [타격](../../core-rules/damage-types/bludgeoning.md)으로 늘어난다.
    - [사냥꾼의 표식](../../spells/level-1/hunters-mark.md)이 붙은 크리처는 그 주문의 시전자가 던진 무기에 명중하면 1d6의 [무기](../../equipment/weapons/weapons.md) 피해를 추가로 받는다.
    - [원소의 도끼](elemental-cleaver.md)의 모든 변형은 무기에 원소를 주입하여, 던질 때 선택한 원소 피해 유형으로 1d6의 피해를 추가로 주게 한다.
    - [연소](../../conditions/burning.md) 상태인 물체를 대상에게 던지면 빗나가더라도 던진 자에게 불이 붙는다. 다만 던진 물체가 땅에만 부딪히면 이 현상은 일어나지 않는다.
  - [투척의 반지](../../equipment/rings/ring-of-flinging.md)와 [거침없는 쿠시고의 장갑](../../equipment/handwear/gloves-of-uninhibited-kushigo.md)은 모든 던지기 공격에 1d4의 [무기](../../equipment/weapons/weapons.md) 피해를 추가한다.
  - 근접 또는 무기 명중 굴림인지를 확인하지 *않는* 무기 피해 증가 효과는 던진 무기 공격에도 *적용된다*. [부식의 반지](../../equipment/rings/caustic-band.md), [지옥황혼 장갑](../../equipment/handwear/helldusk-gloves.md), [격노](rage.md), [성전사의 망토](../../spells/level-3/crusaders-mantle.md) 등이 그 예다.
- 크리처는 무게가 0.2⋅STR2 kg 이하인 아이템과 다른 크리처를 던질 수 있다.[3] 예를 들어 [근력](../../core-rules/abilities/strength.md) 수치가 18이면 던지기의 무게 한도는 64.8 kg (129.6 lb)이다.
  - 중형 인간형(75 kg (150 lb))을 들어 올리려면 근력이 20 이상이어야 한다.
- 던지기는 [추가 공격](../passive/extra-attack.md)을 발동시키며, 추가 공격을 발동시킨 뒤에는 [행동](../../core-rules/resources.md) 없이 사용할 수 있다.
- [광전사](../../classes/subclasses/berserker.md) 바바리안에게는 강화된 던지기 능력인 [격분 던지기](enraged-throw.md)가 있다.
- [술집 싸움꾼](../passive/tavern-brawler.md) 재주는 던지기 피해를 크게 높인다.
- 던지기는 [교묘함](../../equipment/weapon-properties/finesse.md) 속성이 있는 무기를 사용할 때 [암습](sneak-attack-reaction.md) 반응을 발동시킬 수 있다. 피해 유형은 주 무기 손에 장착한 원거리 무기의 피해 유형(보통 [관통](../../core-rules/damage-types/piercing.md))을 따른다. 원거리 무기를 장착하지 않았으면 발동하지 않는다.
- 던진 물체와 크리처는 충분히 높은 곳에서 던지면 [낙하 피해](../../core-rules/falling-damage.md)를 받는다(그리고 압사 피해를 줄 수 있다).
- [결속된 무기](../../conditions/bound-weapon.md)는 던지면 사용자에게 되돌아오지만, 원래 투척 속성이 없었다면 투척 속성을 얻지는 *않는다*.
- 캐릭터의 소지품에 있는 [유도 무기](../../equipment/sets/homing-weapons.md)나 결속된 무기를 던지면, 캐릭터는 행동을 소모하지 않고 그 무기를 주 무기 손에 장착하게 된다.

## 버그

- 고지대에서 투척 무기에 죽은 크리처는, 던지기 공격 자체가 아니라 떨어지는 무기의 압사 피해로 죽었다면 사망 시 경험치를 주지 않을 수 있다. 이 경우 게임은 죽은 대상을 공격자가 아니라 중립 개체가 죽인 것으로 처리한다.
  - 던진 [횃불](../../equipment/weapons/torch.md)에도 똑같이 적용된다.

## 각주

1. ↑ 1.0 1.1 1.2 살아 있는 크리처의 무게는 장착한 아이템이나 소지품에 든 아이템의 영향을 받지 않는다. 무게는 크리처의 [크기](../../core-rules/creature-size.md)에 따라 정해지며, *"살펴보기 -> 상세 정보"*를 클릭해 *"무게:"* 항목에서 확인할 수 있다.
2. ↑ 매개변수는 `Public/Shared/Stats/Generated/Data/Data.txt`에 정의된 `ThrowDistanceMin`, `ThrowDistanceMax`, `ThrowWeightMultiplier`, `ThrowStrengthCapMultiplier`로 정해진다.
3. ↑ `Scripts/thoth/helpers/CommonConditions.khn`에 있는 `CanImprovisedWeaponWeight()`의 정의에 따른 것이다.
