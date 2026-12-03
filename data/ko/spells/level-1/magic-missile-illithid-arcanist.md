---
id: magic-missile-illithid-arcanist
title_en: Magic Missile (Illithid Arcanist)
title_ko: 마법 화살 (일리시드 비전술사)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Magic_Missile_(Illithid_Arcanist)
source_revision: 448986
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Evocation spells
- Actions
- Sources of Force damage
- Bugs
uids:
- Projectile_MagicMissile_MindFlayer
properties:
  Cost: Action
  'Damage: 36~54': 6d4 + 30 Force (1d4 + 5 Force per projectile)
  Details: 'Range: 30 m (100 ft)'
---

# 마법 화살 (일리시드 비전술사) (Magic Missile (Illithid Arcanist))

**마법 화살**은 [1레벨 방출술 주문](https://bg3.wiki/wiki/Spells)이다. [일리시드 비전술사](https://bg3.wiki/wiki/Illithid_Arcanist) 고유의 [마법 화살](https://bg3.wiki/wiki/Magic_Missile) 버전으로, 일반 주문을 4레벨로 상위 시전한 것과 대략 같다. 파티원은 배울 수 없다.

## 설명

마법 역장 다트 여섯 발을 만들어, 각각 대상에게 1d4 + 5의 [역장](https://bg3.wiki/wiki/Force) 피해를 줍니다.

다트는 항상 대상에 명중하며, 각각 따로 대상을 지정할 수 있습니다.

## 속성

- **비용**: [행동](https://bg3.wiki/wiki/Resources#Action)
- **피해: 36~54**: 6d4 + 30 [역장](https://bg3.wiki/wiki/Force) (투사체당 1d4 + 5 [역장](https://bg3.wiki/wiki/Force))
- **세부 정보**: 사거리: 30 m (100 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Projectile_MagicMissile_MindFlayer`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 습득 방법

사용하는 크리처: [일리시드 비전술사](https://bg3.wiki/wiki/Illithid_Arcanist)

## 비고

- 이 주문의 사거리는 30 m (100 ft)로 유난히 길다. 그래서 [일리시드 비전술사](https://bg3.wiki/wiki/Illithid_Arcanist)는 멀리 후방에서 파티를 노릴 수 있다.
- 1레벨 주문으로만 분류되어 있지만, 4레벨로 시전한 일반 [마법 화살](https://bg3.wiki/wiki/Magic_Missile)(투사체 여섯 발)과 같다.
- 일리시드 비전술사는 [강화된 방출술](https://bg3.wiki/wiki/Empowered_Evocation)도 갖고 있어 화살마다 피해가 +4 더해진다. 이는 게임 내 툴팁에 반영되어 있지 않다.

## 버그

- 주문 검사 목록이 불완전한 탓에, [방패](https://bg3.wiki/wiki/Shield_(spell))를 반응으로 사용한 *뒤* 그 턴의 남은 시간 동안에는 방패가 이 마법 화살의 피해를 줄이지 못한다.
