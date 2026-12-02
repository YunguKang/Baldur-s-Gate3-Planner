---
id: heroes-feast
title_en: Heroes' Feast
title_ko: 영웅들의 연회
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-6
source_url: https://bg3.wiki/wiki/Heroes'_Feast
source_revision: 413392
source_lastmod: '2026-11-28T13:24:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 6 Spells
- Conjuration spells
- Actions
- Item summoning actions
uids:
- Shout_HeroesFeast
properties:
  Cost: Action + Level 6 Spell Slot
  Details:
  - 'Range: Self'
  - 'AoE: 18 m (60 ft) Radius'
---

# 영웅들의 연회 (Heroes' Feast)

**영웅들의 연회**는 [6레벨 소환술 주문](../spells.md)이다. 주문시전자가 풍성한 연회 음식을 소환해 자신과 아군을 강화하고 의지를 북돋울 수 있게 해 준다.

## 설명

자신과 주변의 모두가 [중독](../../conditions/technical/poisoned-status-group.md), [질병](../../conditions/technical/diseased-status-group.md), [공포 (상태 그룹)](../../conditions/technical/frightened-status-group.md)에 걸리지 않습니다. 모두의 최대 [생명력](../../core-rules/hit-points.md)이 12 증가하고, [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [6레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 자신
  - 효과 범위: 18 m (60 ft) 반경

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Shout_HeroesFeast`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), UnavailableInDialogs

## 아이템: 연회 물자

**[연회 물자](https://bg3.wiki/wiki/Feast_Supplies)** (1x) – 지속 시간: 10턴

**속성**

- [기타](../../items/other/miscellaneous.md)
- 가격: 22 gp
- 무게: 2.5 kg (5 lb)

## 상태: 완전히 배부름

**[완전히 배부름](../../conditions/thoroughly-stuffed.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- [질병](../../conditions/technical/diseased-status-group.md), [중독](../../conditions/technical/poisoned-status-group.md), [공포](../../conditions/technical/frightened-status-group.md)에 면역이다.
- 모든 [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻는다.
- 최대 [생명력](../../core-rules/hit-points.md)이 12 증가한다.

## 습득 방법

클래스:

- 클래스 레벨 11: [클레릭](../../classes/cleric.md), [드루이드](../../classes/druid.md)

## 비고

- 10턴 동안 유지되는 임시 *연회 물자* 보관함을 만든다. 보관함에는 [영웅들의 연회 식탁](https://bg3.wiki/wiki/Heroes'_Feast_Table)에서 나온 [야영 물자](../../items/consumables/camp-supplies.md) 46-58개와 [물](https://bg3.wiki/wiki/Water) 1병이 들어 있다. 보관함이 사라지면 이 아이템들은 바닥에 떨어진다.
- 시전자가 이 주문의 준비를 해제하면 주문의 강화 효과가 사라진다.
- 영웅들의 연회는 사거리와 시야 안에 있는 모든 파티원을 강화하며, 패밀리어와 소환수도 포함된다. 따라서 영웅들의 연회는 대체로 소환수를 모두 소환한 뒤에 시전하는 것이 좋다.
- 영웅들의 연회로 얻는 생명력 12는 [원조](../level-2/aid.md)처럼 최대 생명력을 올려 주는 다른 별개의 보너스와 중첩된다.
- 이 주문이 영향을 받은 크리처를 [독](../../core-rules/damage-types/poison.md) 피해 전반에 면역으로 만들지는 않지만, [죽음의 구름](../level-5/cloudkill.md)은 [중독 상태 유형](../../conditions/technical/poisoned-status-group.md)에 속하는 [죽음의 구름](https://bg3.wiki/wiki/Cloudkill_(condition)) 상태를 통해 피해를 준다. 영웅들의 연회는 크리처를 이 상태에 면역으로 *만들어 주므로*, 결과적으로 죽음의 구름 전체에 면역이 된다.
- 영웅들의 연회의 주문 영창은 **Maior Et Fortior**로, 라틴어로 *"더 크고 더 강하게"*라는 뜻이다.
