---
id: daylight-enchant-item
title_en: 'Daylight: Enchant Item'
title_ko: '태양광: 아이템 마법 부여'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Daylight:_Enchant_Item
source_revision: 365859
source_lastmod: '2026-11-28T13:23:20Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Evocation spells
- Actions
- Bugs
uids:
- Target_Daylight_Enchantment
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'AoE: 15 m (50 ft) Radius'
---

# 태양광: 아이템 마법 부여 (Daylight: Enchant Item)

**태양광: 아이템 마법 부여**는 [3레벨 방출술 주문](https://bg3.wiki/wiki/Spells)이다. [태양광](https://bg3.wiki/wiki/Daylight) 주문의 변형이다. 이 변형은 주문시전자가 아이템을 강화해 태양처럼 빛나게 할 수 있게 해 준다.

## 설명

아이템이나 무기를 강화해 태양의 빛으로 빛나게 하고 주변의 모든 어둠을 몰아냅니다. 대상은 주 무기 손에 무기를 들고 있어야 합니다.

## 속성

- **비용**: [행동](https://bg3.wiki/wiki/Resources#Action) + [3레벨 주문 슬롯](https://bg3.wiki/wiki/Spells#Spell_slots)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 효과 범위: 15 m (50 ft) 반경

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_Daylight_Enchantment`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 태양광

**[태양광](https://bg3.wiki/wiki/Daylight_(condition))**

지속 시간: 20턴

[민첩](https://bg3.wiki/wiki/Dexterity) [내성 굴림](https://bg3.wiki/wiki/Saving_throws) ([주문 내성 난이도](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- 태양의 빛으로 빛난다. 반경 15 m (50 ft) 안의 [어둠](https://bg3.wiki/wiki/Darkness_(cloud))을 몰아낸다.
- 이 주문의 아이템 강화 버전은 대상 크리처가 주 무기 손에 [무기](https://bg3.wiki/wiki/Weapons)를 들고 있어야 한다.

## 습득 방법

이 주문은 다음 주문의 변형이다:<br>[태양광](https://bg3.wiki/wiki/Daylight)

## 비고

- 사거리 안의 어둠 구름은 이 주문을 대상에게 처음 시전할 때만 몰아낸다.
- [언더다크](https://bg3.wiki/wiki/Underdark)에 있는 동안에는 [서서 꽃](https://bg3.wiki/wiki/Sussur_Bloom)을 이 주문의 빛에 노출시켜도 시들지 않는다.

## 버그

- 이 주문과 [주문 보관함](https://bg3.wiki/wiki/Daylight)의 게임 내 설명에는 모두 이 변형의 제한이 20턴이라고 적혀 있지만, 캐릭터에게 걸면 그 캐릭터가 주 무기 손에 든 무기에 [긴 휴식](https://bg3.wiki/wiki/Long_rest) 전까지 효과가 적용되며, 시전자가 활성 파티에서 빠져도 유지된다.
- [두에르가](https://bg3.wiki/wiki/Duergar), [드로우](https://bg3.wiki/wiki/Drow) 및 다른 NPC를 사거리 안에서 이 주문의 빛에 노출시키면 [햇빛 민감성](https://bg3.wiki/wiki/Sunlight_Sensitivity)이 발동하지만, 플레이어가 볼 수 있는 상태 효과는 표시되지 않는다(예를 들어 캐릭터 시트를 살펴봐도 지속 효과나 상태로 나타나지 않는다). 다만 전투 기록을 확인하면 [불리점](https://bg3.wiki/wiki/Disadvantage)이 적용되는 것을 볼 수 있다.
- 이 주문은 코딩 실수 때문에 아군이 아닌 크리처에게 시전할 수 없다. 실수가 없었다면 대상은 효과를 피하기 위해 시전자의 [주문 내성 난이도](https://bg3.wiki/wiki/Spell_save_DC)와 같은 난이도의 [민첩](https://bg3.wiki/wiki/Dexterity) [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)을 해야 했을 것이다.
