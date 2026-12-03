---
id: mass-cure-wounds
title_en: Mass Cure Wounds
title_ko: '집단 상처 치료'
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-5
source_url: https://bg3.wiki/wiki/Mass_Cure_Wounds
source_revision: 380616
source_lastmod: '2026-11-28T13:23:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Actions
- Sources of healing
uids:
- Target_CureWounds_Mass
properties:
  Cost: Action + Level 5 Spell Slot
  'Healing: 3~24 + modifiers': 3d8 + Spellcasting modifier Healing
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Targets: 6 allies'
---

# 집단 상처 치료 (Mass Cure Wounds)

**집단 상처 치료**는 [5레벨 방출술 주문](../spells.md)이다. 주문시전자가 여러 아군을 치유할 수 있게 해 준다.

## 설명

마음을 가라앉히는 에너지의 울림을 방출하여 자신과 주변 아군을 치유합니다.

언데드와 구조물에게는 효과가 없습니다

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [5레벨 주문 슬롯](../spells.md)
- **치유: 3~24 + 수정치**: 3d8 + [주문 시전 수정치](../spells.md) [치유](../../core-rules/healing.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 대상: 아군 6명

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 5레벨을 넘는 주문 슬롯 레벨마다 [생명력](../../core-rules/hit-points.md)을 1d8 추가로 치유한다.

## 기술 정보

UID

`Target_CureWounds_Mass`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 습득 방법

클래스:

- 클래스 레벨 9: [바드](../../classes/bard.md), [클레릭](../../classes/cleric.md), [드루이드](../../classes/druid.md), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (숲), [생명 권역](../../classes/subclasses/life-domain.md) (권역 주문)

사용하는 크리처: [아엘리스 (주먹단 신병)](https://bg3.wiki/wiki/Aelis_(Fist_Recruit)), [박시](https://bg3.wiki/wiki/Bakshi), [크리크라이더](https://bg3.wiki/wiki/Creekrider), [데인](https://bg3.wiki/wiki/Dain), [다르보나](../../creatures/darbonna.md), [두랑가](https://bg3.wiki/wiki/Duranga), [에데노사](../../creatures/edenosa.md), [에드위나](https://bg3.wiki/wiki/Edwynna), [호프](../../creatures/hope.md), [제흘라르](https://bg3.wiki/wiki/J'ehlar), [매드스틴](https://bg3.wiki/wiki/Madstene), [파뇰라](https://bg3.wiki/wiki/Pagnola), [파넬리스](https://bg3.wiki/wiki/Phanellis), [실빙](https://bg3.wiki/wiki/Syllving), [천둥 (불주먹)](https://bg3.wiki/wiki/Thunder_(Flaming_Fist)), [울린](https://bg3.wiki/wiki/Ulinn)

## 비고

- 이 주문은 [헬라이더의 긍지](https://bg3.wiki/wiki/Hellrider's_Pride), [속삭이는 약속](../../equipment/rings/the-whispering-promise.md), [원조와 위안의 장화](../../equipment/footwear/boots-of-aid-and-comfort.md)처럼 치유 시 버프를 주는 아이템을 여러 개 착용한 캐릭터가 시전하면 특히 효과적이며, 한 번에 파티 전체를 치유하고 버프를 줄 수 있다.
