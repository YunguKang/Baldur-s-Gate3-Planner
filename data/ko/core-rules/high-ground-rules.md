---
id: high-ground-rules
title_en: High ground rules
title_ko: 고지대 규칙
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/High_ground_rules
source_revision: 441908
source_lastmod: '2026-11-10T20:29:38Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# 고지대 규칙 (High ground rules)

**고지대**는 발더스 게이트 3 전투의 중요한 메커니즘이다. 적보다 높은 고지대를 차지하면 사거리 증가와 명중 굴림 보너스를 비롯한 여러 이점을 얻는다.

## 명중 굴림 수정치

공격자와 대상 사이에 고도 차이가 충분하면 명중 굴림에 고도 수정치가 적용된다. 대상보다 2.5 m (8 ft) 위에 있으면 공격자는 명중 굴림에 +2 "고지대" 보너스를 받는다. 대상보다 2.5 m (8 ft) 아래에 있으면 공격자는 명중 굴림에 -2 "저지대" 페널티를 받는다. 적을 대상으로 지정하면 이 수정치는 적의 생명력 막대 아래에 다른 수정치와 함께 표시된다.

[명사수](https://bg3.wiki/wiki/Feats#Sharpshooter) 재주는 원거리 무기 명중 굴림의 저지대 페널티를 없앤다.

이 고지대 규칙은 근접 공격을 포함한 *모든* 명중 굴림에 적용된다. 다만 근접 공격은 고도가 의미를 가질 만큼 사거리가 긴 경우가 드물어서 실제로 적용되는 일은 거의 없다. 몇 가지 예외가 있는데, [가시 채찍](https://bg3.wiki/wiki/Thorn_Whip)(사거리 9 m (30 ft)의 근접 주문 공격), [불뱀의 송곳니](https://bg3.wiki/wiki/Fangs_of_the_Fire_Snake)(사거리 6 m (20 ft)의 근접 비무장 공격), [급강하 타격](https://bg3.wiki/wiki/Diving_Strike)(어차피 더 높은 곳에서 도약해야 한다), [돌격자: 무기 공격](https://bg3.wiki/wiki/Charger:_Weapon_Attack)(고도 변화가 충분히 큰 경사를 오르내리며 돌격할 때) 등이다. 반면 [추가 긴 간격](https://bg3.wiki/wiki/Extra_Reach) 무기를 사용한 공격은 수직 간격이 늘어나지 *않으므로*, 고지대 수정치가 적용될 만큼 수직 사거리가 충분하지 않다.

## 사거리 연장

보통 사거리를 따질 때는 공격자와 대상 사이의 수평 거리만 중요하고 수직 거리는 무시된다. 구체적으로, 능력으로 대상을 지정할 수 있는 영역은 반경이 능력의 사거리와 같은 수직 원기둥[1](공격자가 이 원기둥의 중심에 있다)이며, 구가 아니다.

대부분의 원거리

능력은

[2]

더 낮은 고도에 있는 적을 대상으로 할 때 고도 차이만큼 사거리가 늘어난다. 예를 들어 9 m (30 ft) 아래에 있는 대상에 대한 원거리 무기 공격(사거리 18 m (60 ft))의 최대 수평 사거리는 27 m (90 ft)이다. 이 경우 공격자와 대상 사이의 실제 거리는

Distance=(27m)2+(9m)2=28.4m

로, 공격의 일반 사거리를 한참 넘는다. 그러나 더 높은 고도에 있는 대상을 공격할 때 그에 상응하는 사거리 페널티는 없다.

원거리 무기의 *최대 유효 사거리*는 그 무기의 *일반 공격 사거리*다. 이를 넘어서면 공격자는 "대상이 일반 사거리 밖에 있음" 페널티를 받아 명중 굴림에 [불리점](advantage.md)이 적용된다. 능력의 공격 사거리와 달리, 이 유효 사거리는 고지대 사거리 연장으로 늘어나지 *않는다*. 또한 수평 성분만이 아니라 공격자와 대상 사이의 실제 거리로 측정한다. 따라서 최대 공격 사거리와 무기의 유효 사거리는 고도가 같을 때는 동일하지만, 고도 *차이*가 있을 때는 서로 달라진다. 실질적으로 이 페널티는 고도로, 특히 고지대 사거리 연장으로 공격 사거리를 늘릴 때만 마주치게 된다. 주문 공격에는 최대 유효 사거리가 없으며, 일반 사거리 너머를 공격해도 이 페널티를 받지 않는다.

## 비고 및 참고 자료

1. ↑ 대부분의 원거리 능력에서 이 원기둥의 높이는 무한하다(`TargetFloor`와 `TargetCeiling` 값이 모두 `-1`이거나, [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag)) 주문 플래그가 있다). 근접 사거리 능력에서는 이 원기둥의 높이가 보통 캐릭터의 키보다 위로 뻗지 않는다(`TargetCeiling` 값이 `0`).
2. ↑ [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)) 주문 플래그가 있는 모든 능력이 여기에 해당한다.
