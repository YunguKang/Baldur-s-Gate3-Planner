---
id: restore-vitality
title_en: Restore Vitality
title_ko: 활력 회복
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Restore_Vitality
source_revision: 449076
source_lastmod: '2026-11-28T13:25:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Evocation spells
- Bonus actions
- Sources of healing
uids:
- Target_AuraOfVitality_Activate
properties:
  Cost: Bonus Action
  'Healing: 2~12': 2d6 Healing
  Details: 'Range: 9 m (30 ft)'
---

# 활력 회복 (Restore Vitality)

**활력 회복**은 [3레벨 방출술 주문](https://bg3.wiki/wiki/Spells)이다. [활력의 수호자](https://bg3.wiki/wiki/Warden_of_Vitality)를 시전하면 부여되는 상황 한정 주문으로, [추가 행동](https://bg3.wiki/wiki/Resources#Bonus_Action)만 써서 시전자나 아군을 치유한다.

## 설명

추가 행동을 사용해 자신이나 근처의 아군을 치유합니다.

## 속성

- **비용**: [추가 행동](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **치유: 2~12**: 2d6 [치유](https://bg3.wiki/wiki/Healing)
- **세부 정보**: 사거리: 9 m (30 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_AuraOfVitality_Activate`

주문 플래그

[Temporary](https://bg3.wiki/wiki/Temporary_(spell_flag))

## 습득 방법

주문으로 부여:

- [활력의 수호자](https://bg3.wiki/wiki/Warden_of_Vitality)

## 비고

- 이 행동은 [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)) 플래그가 없으므로 엄밀히는 주문이 아니다. 따라서 [주문 반격](https://bg3.wiki/wiki/Counterspell), [변형 마법](https://bg3.wiki/wiki/Metamagic), [야생 마법](https://bg3.wiki/wiki/Wild_Magic_(passive_feature)) 등 주문에만 적용되는 효과와는 상호작용하지 않는다. 다만 [생명의 사도](https://bg3.wiki/wiki/Disciple_of_Life)(보통은 주문에만 작동한다)는 이 행동에도 작동하도록 따로 코딩되어 있다.
