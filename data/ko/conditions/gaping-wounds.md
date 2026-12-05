---
id: gaping-wounds
title_en: Gaping Wounds
title_ko: 벌어진 상처
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Gaping_Wounds
source_revision: 443536
source_lastmod: '2026-11-28T13:54:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Condition pages with honour properties
- Has status groups
- No tick type
- Has status properties
- Bugs
- Conditions
uids:
- GAPING_WOUND
- GAPING_WOUND
---

# 벌어진 상처 (Gaping Wounds)

**벌어진 상처**

- 이 크리처에게 명중한 공격은 2 [관통](../core-rules/damage-types/piercing.md) 피해를 추가로 준다.
- 치유를 받으면 제거된다.

### 명예 모드

- +2 추가 피해가 대신 원래 공격의 피해 굴림에 더해지며, 그 공격의 피해 유형을 따른다.

## 기술 정보

UID

`GAPING_WOUND`

[중첩 ID](../core-rules/conditions.md): `GAPING_WOUND`

[상태 그룹](../core-rules/status-groups.md): [SG_Condition](technical/sg-condition.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## 버그

- 2 [관통](../core-rules/damage-types/piercing.md) 피해는 [예언: 살짝 찌르기](prophecy-a-little-prick.md)처럼 관통 피해가 필요한 효과를 발동시키지 않는다. 적에게 들어가는 관통 피해가 공격자에게서 나오는 것이 아니라 적*에게* 걸린 지속 효과에서 나오기 때문이며, 그런 효과가 발동하려면 피해가 공격자에게서 나와야 한다.
- 명예 모드에서는 이 상태가 [피해 라이더](https://bg3.wiki/wiki/Damage_rider)를 발동시키지 않도록 효과가 피해 굴림에 단순히 +2를 더하는 것으로 바뀐다. 그 결과 항상 관통 피해 +2를 주는 대신 공격의 원래 피해 유형을 따른다.
  - 이 추가 피해에는 명중 굴림 여부를 확인하는 조건도 없어서, *모든* 피해원에 피해를 더한다.

## 벌어진 상처의 출처

- [물기 (알리오라무스)](../features/actions/bite-alioramus.md)
- [물기 (클로커)](../features/actions/bite-cloaker.md)
- [다중 공격 (클로커)](../features/actions/multiattack-cloaker.md)
- [영체 무기: 창](../spells/level-2/spiritual-weapon-spear.md)
- [영체 무기: 삼지창](../spells/level-2/spiritual-weapon-trident.md)
- [관통 사격](../features/actions/piercing-shot.md)
- [관통 타격](../features/actions/piercing-strike.md)
- [관통 타격 (영체 무기)](../features/actions/piercing-strike-spiritual-weapon.md)
