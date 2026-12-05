---
id: soul-pillar-proximity-condition
title_en: Soul Pillar Proximity (condition)
title_ko: 영혼 기둥 근접 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Soul_Pillar_Proximity_(condition)
source_revision: 447877
source_lastmod: '2026-11-28T13:55:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- Has stack priority
- Has status properties
- Bugs
- Conditions
uids:
- LOW_RAPHAEL_PILLARCOUNTER_1
- LOW_RAPHAEL_PILLARCOUNTER_2
- LOW_RAPHAEL_PILLARCOUNTER_3
- LOW_RAPHAEL_PILLARCOUNTER_4
- LOW_RAPHAEL_PILLAR_STATUS_VISUAL_1
- LOW_RAPHAEL_PILLAR_STATUS_VISUAL_2
- LOW_RAPHAEL_PILLAR_STATUS_VISUAL_3
- LOW_RAPHAEL_PILLAR_STATUS_VISUAL_4
- LOW_RAPHAEL_PILLARCOUNTER_1
---

# 영혼 기둥 근접 (상태) (Soul Pillar Proximity (condition))

**영혼 기둥 근접**

- 라파엘은 영혼 기둥에 둘러싸여 있어, 라파엘의 공격이 (기둥 하나당) 1d12 [화염](../core-rules/damage-types/fire.md) 피해를 추가로 주고 [민첩](../core-rules/abilities/dexterity.md) 수치에 (기둥 하나당) +3 보너스를 받는다.

## 기술 정보

UIDs

`LOW_RAPHAEL_PILLARCOUNTER_1`

`LOW_RAPHAEL_PILLARCOUNTER_2`

`LOW_RAPHAEL_PILLARCOUNTER_3`

`LOW_RAPHAEL_PILLARCOUNTER_4`

`LOW_RAPHAEL_PILLAR_STATUS_VISUAL_1`

`LOW_RAPHAEL_PILLAR_STATUS_VISUAL_2`

`LOW_RAPHAEL_PILLAR_STATUS_VISUAL_3`

`LOW_RAPHAEL_PILLAR_STATUS_VISUAL_4`

[중첩 ID](../core-rules/conditions.md): `LOW_RAPHAEL_PILLARCOUNTER_1`

[중첩 우선순위](../core-rules/conditions.md): 1

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [DisablePortraitIndicator](technical/status-properties-disableportraitindicator.md)

## 지속 효과: 영혼 기둥 근접

[영혼 기둥 근접](../features/passive/soul-pillar-proximity.md)

남아 있는 영혼 기둥 하나마다 라파엘의 공격은 1d12 [화염](../core-rules/damage-types/fire.md) 피해를 추가로 주고, 라파엘은 [민첩](../core-rules/abilities/dexterity.md) 수치에 +3 보너스를 받는다.

## 비고

- 영혼 기둥 하나마다 추가 피해와 민첩 보너스가 1중첩씩 부여되므로, 이 상태의 설명문은 부여된 이득에 맞게 바뀐다.
- 최댓값은 추가 [화염](../core-rules/damage-types/fire.md) 피해 4-48과 민첩 수치 +12 보너스다.

## 버그

- 이 효과의 게임 내 설명문에는 민첩 판정과 내성 굴림에 +3 보너스를 받는다고 적혀 있지만, 실제로는 민첩 수치 전체에 +3 보너스를 받는다. 이 경우 민첩 판정과 내성 굴림에 미치는 영향은 더 작지만 방어력도 함께 오른다.

## 영혼 기둥 근접 상태를 가진 크리처

- [라파엘](../creatures/raphael.md)

## 간단 미리보기

근처의 영혼 기둥 하나마다 +1d12 [화염](../core-rules/damage-types/fire.md) 피해와 +3 [민첩](../core-rules/abilities/dexterity.md)을 부여한다.
