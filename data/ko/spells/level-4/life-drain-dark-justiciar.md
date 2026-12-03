---
id: life-drain-dark-justiciar
title_en: Life Drain (Dark Justiciar)
title_ko: 생명력 흡수 (어둠의 심판관)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Life_Drain_(Dark_Justiciar)
source_revision: 430870
source_lastmod: '2026-11-28T13:28:53Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Necromancy spells
- Constitution saving throws
- Actions
- Sources of Necrotic damage
- Bugs
uids:
- Target_SHA_Justiciar_LifeDrain
properties:
  Cost: Action
  'Damage: 2~16': 2d8 Necrotic
  Details:
  - 'CON Save (DC 14) (On Save: Target takes half damage but isn''t Life Drained)'
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# 생명력 흡수 (어둠의 심판관) (Life Drain (Dark Justiciar))

> 이 문서는 [어둠의 심판관](https://bg3.wiki/wiki/Dark_Justiciar)이 사용하는 생명력 흡수 주문에 관한 것이다. [레이스](https://bg3.wiki/wiki/Wraith)가 사용하는 행동은 [생명력 흡수](https://bg3.wiki/wiki/Life_Drain) 문서를 참고.

**생명력 흡수**는 [4레벨 사령술 주문](https://bg3.wiki/wiki/Spells)이다. 파티원은 습득할 수 없다.

## 설명

2d8의 [사령](https://bg3.wiki/wiki/Necrotic) 피해를 주고 최대 생명력을 5 감소시킵니다. 최대 생명력이 영이 되면 대상은 죽습니다.

## 속성

- **비용**: [행동](https://bg3.wiki/wiki/Resources#Action)
- **피해: 2~16**: 2d8 [사령](https://bg3.wiki/wiki/Necrotic)
- **세부 정보**
  - [건강](https://bg3.wiki/wiki/Constitution) [내성 굴림](https://bg3.wiki/wiki/Saving_throws) ([난이도](https://bg3.wiki/wiki/DC) 14) (내성 성공 시: 대상은 절반의 피해를 받지만 생명력 흡수 상태가 되지는 않는다)
  - 근접: 1.5 m (5 ft)
  - 재충전: 턴마다

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_SHA_Justiciar_LifeDrain`

주문 플래그

[IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 생명력 흡수

**[생명력 흡수](https://bg3.wiki/wiki/Life_Drain_(condition))**

지속 시간: 4턴

- 최대 생명력이 2d8 감소한다. 최대 생명력이 0으로 감소하면 크리처는 죽는다.

## 습득 방법

사용하는 크리처: [심판관 성전사](https://bg3.wiki/wiki/Justiciar_Crusader), [심판관 성전사 나이트미스트](https://bg3.wiki/wiki/Justiciar_Crusader_Nightmist), [심판관 성전사 아울탈론](https://bg3.wiki/wiki/Justiciar_Crusader_Owltalon)

## 버그

- 내성 굴림에 성공하면, 다른 대부분의 주문처럼 2d8 피해의 절반을 주는 대신 1d8의 피해를 준다.
