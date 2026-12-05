---
id: tavern-brawler
title_en: Tavern Brawler
title_ko: 술집 싸움꾼
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Tavern_Brawler
source_revision: 438927
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
- Applies to Wild Shape
uids:
- TavernBrawler
---

# 술집 싸움꾼 (Tavern Brawler)

**술집 싸움꾼**은 같은 이름의 [재주](../../feats/feats.md)가 부여하는 지속 효과 특성이다. [비무장 타격](../actions/unarmed-strike.md), [던지기](../actions/throw.md) 공격, [임기응변 근접 무기](../actions/improvised-melee-weapon.md) 공격의 명중률과 피해를 올린다.

## 설명

비무장 공격을 하거나, 즉석 무기를 쓰거나, 무언가를 던질 때 근력 [수정치](../../core-rules/abilities.md)가 피해와 [명중 굴림](../../core-rules/attacks.md)에 한 번 더 더해집니다.

## 기술 정보

UID

`TavernBrawler`

속성 플래그: Highlighted

스탯 펑터 컨텍스트: `OnAttack`

## 습득 방법

부여하는 재주: [술집 싸움꾼 (재주)](../../feats/feats.md)

## 비고

- 이 재주는 항상 [근력](../../core-rules/abilities/strength.md) 수정치를 더한다. 예를 들어 [비무장 타격](../actions/unarmed-strike.md)을 [민첩](../../core-rules/abilities/dexterity.md)으로 하면 민첩 수정치와 근력 수정치가 한 번씩 더해진다.
- [야생 변신](../actions/wild-shape.md) 중인 드루이드도 이 보너스를 받는다. 단, [화염](../actions/wild-shape-fire-myrmidon.md), [물](../actions/wild-shape-water-myrmidon.md), [공기 미르미돈](../actions/wild-shape-air-myrmidon.md) 형태일 때는 예외다.
- 근력 수정치가 음수인 캐릭터(와 야생 변신 형태)는 이 재주 때문에 명중 굴림과 피해 굴림이 한 번 더 깎인다.
  - 다만 [던지기](../actions/throw.md)와 [임기응변 근접 무기](../actions/improvised-melee-weapon.md) 공격의 피해에는 적용되지 않는다.[1] 술집 싸움꾼이 0 미만의 피해를 줄 수 없는 별도의 피해 원천을 더하기 때문이다.
- 크리처가 던져지면 착지할 때 술집 싸움꾼의 추가 피해를 받는다.[1]
- 이 재주는 특히 높은 근력과 함께 쓸 때 게임에서 가장 강한 재주 중 하나로 여겨진다. 명중 확률과 피해를 모두 크게 올리기 때문이다.[3] 여러 시너지 효과도 누린다:
  - [하플링의 행운](halfling-luck.md)은 술집 싸움꾼 덕분에 명중 굴림이 2 이상이면 성공하는 상황에서 [치명적 실패](https://bg3.wiki/wiki/Critical_miss) 확률을 크게 줄인다. 보통 그런 공격이 빗나갈 확률은 20분의 1이지만, 하플링은 400분의 1에 불과하다 ([이점](../../core-rules/advantage.md)이 있으면 160,000분의 1).
  - 던지기 공격이나 임기응변 근접 무기 공격을 할 때 술집 싸움꾼의 추가 피해는 [DRS](https://bg3.wiki/wiki/DRS)로 취급된다.[1]

## 버그

- 패치 8 기준으로, [던지기](../actions/throw.md)로 공격할 때 이 재주의 보너스 피해는 [튼튼함](../../conditions/sturdy.md) 및 비슷한 상태를 무시한다.[1]
- 패치 8 기준으로, 시전자가 [야생 변신](../actions/wild-shape.md) 중이면 이 재주가 여러 주문과 효과의 피해에 적용된다. [가시 성장](../../spells/level-2/spike-growth.md) 같은 주문과 [유독 포자 수류탄](../../items/consumables/noxious-spore-grenade.md) 같은 아이템이 여기에 포함된다. 근력이 낮은 야생 변신 형태는 이런 주문과 효과의 피해 굴림에 페널티를 받는다.
  - [부식성 침](../actions/corrosive-spit.md)의 [산성](../../core-rules/damage-types/acid.md) 피해나 [접지된 천둥 타격](../actions/grounded-thunder-strike.md)의 [천둥](../../core-rules/damage-types/thunder.md) 피해처럼 야생 변신 중 공격에 붙는 추가 원소 피해는 명예 모드에서도 피해 보너스를 추가로 받는다.
- 던지기 공격과 [임기응변 근접 무기](../actions/improvised-melee-weapon.md) 공격에 적용되는 술집 싸움꾼의 추가 피해는 피해 유형이 없어서 결코 저항할 수 없다.[1] [만능 저항 영약](../../items/consumables/elixir-of-universal-resistance.md)이나 [수호의 유대](../../spells/level-2/warding-bond.md)로도 마찬가지다 (이 경우 시전자와 대상 모두 피해를 전부 받는다). 고정 수치 피해 감소 효과는 그대로 적용된다.
- 명예 모드에서 임기응변 근접 무기 공격은 술집 싸움꾼의 추가 피해를 받지 않는다. 명중 굴림 보너스는 예상대로 받는다.
  - [투척](../../equipment/weapon-properties/thrown.md) 무기가 아닌 것에 던지기를 쓰면 임기응변 근접 무기와 비슷하게 작동하지만, 던지기 공격은 항상 술집 싸움꾼의 명중 굴림 보너스와 피해 보너스를 모두 받는다. 다만 명예 모드에서 크리처를 던지면 그 크리처는 착지할 때 술집 싸움꾼의 추가 피해를 받지 않는다.

## 각주

1. ↑ 1.0 1.1 1.2 1.3 1.4 명예 모드 제외.
2. ↑ [(BG3) Why exactly is Tavern Brawler so OP?](https://www.youtube.com/watch?v=hnNoKqwdvLs) – ethan
3. ↑ 이는 D&D 5e의 제한된 정확도 원칙[2]에서 크게 벗어난 것이라고 볼 수 있다. 이 원칙은 방어력, 난이도, 굴림 수정치를 일정 범위 안에 묶어, 행동의 결과가 겹겹이 쌓인 고정 수정치가 아니라 d20 굴림으로 정해지게 하려는 것이다.
