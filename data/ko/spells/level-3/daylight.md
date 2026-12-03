---
id: daylight
title_en: Daylight
title_ko: 태양광
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Daylight
source_revision: 417566
source_lastmod: '2026-11-28T13:23:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 3 Spells
- Evocation spells
- Actions
- Bugs
- Light Emitting
uids:
- Target_Daylight_Container
properties:
  Cost: Action + Level 3 Spell Slot
  Details: 'Range: 18 m (60 ft)'
---

# 태양광 (Daylight)

**태양광**은 [3레벨 방출술 주문](../spells.md)이다. 주문시전자가 빛의 구체를 소환하거나 아이템에 마법을 부여해 태양처럼 빛나게 하여 어둠을 걷어 낼 수 있게 해 준다.

## 설명

아이템에 마법을 부여해 태양처럼 빛나게 하거나, 주변의 모든 어둠을 걷어 내는 햇빛의 구체를 소환합니다.

아이템에는 20턴 동안만 태양광을 부여할 수 있습니다.*[참고: 버그]*

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **세부 정보**: 사거리: 18 m (60 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_Daylight_Container`

주문 플래그

CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 변형

- [태양광: 구체](https://bg3.wiki/wiki/Daylight:_Sphere)
- [태양광: 아이템 마법 부여](https://bg3.wiki/wiki/Daylight:_Enchant_Item)

## 상태: 태양광

**[태양광](https://bg3.wiki/wiki/Daylight_(condition))**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 태양의 빛으로 빛난다. 15 m (50 ft) 반경 안의 [어둠](../../core-rules/surfaces/darkness-cloud.md)을 걷어 낸다.
- 이 주문의 [아이템 강화](https://bg3.wiki/wiki/Daylight:_Enchant_Item) 버전은 대상 크리처가 주 무기 손에 [무기](../../equipment/weapons/weapons.md)를 들고 있어야 한다.

## 습득 방법

클래스:

- 클래스 레벨 5: [클레릭](../../classes/cleric.md), [드루이드](../../classes/druid.md), [소서러](../../classes/sorcerer.md), [빛 권역](../../classes/subclasses/light-domain.md) (권역 주문), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (초원)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 9: [레인저](../../classes/ranger.md), [팔라딘](../../classes/paladin.md)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

## 비고

- 태양광은 [언더다크](../../locations/underdark.md)에 있는 [서서 꽃](https://bg3.wiki/wiki/Sussur_Bloom)을 시들게 하지 않는다.

## 버그

- [두에르가](../../races/dwarf.md), [드로우](../../races/drow.md) 등의 NPC를 이 주문의 어느 변형에든 노출시키면 [햇빛 민감성](https://bg3.wiki/wiki/Sunlight_Sensitivity)이 발동하지만, 플레이어가 볼 수 있는 상태 효과는 표시되지 않는다(예: 캐릭터 시트를 살펴봐도 지속 효과나 상태로 나타나지 않는다). 그래도 전투 기록을 확인하면 [불리점](../../core-rules/advantage.md)이 적용되는 것을 볼 수 있다.
- 아이템 강화 변형의 게임 내 설명에는 20턴 제한이 적혀 있지만, 캐릭터에게 적용하면 효과는 그 캐릭터가 주 무기 손에 든 무기에 [긴 휴식](../../core-rules/resting.md) 전까지 적용되며, 시전자가 더 이상 활동 중인 파티에 없어도 유지된다.
