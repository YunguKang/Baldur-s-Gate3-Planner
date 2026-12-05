---
id: atrophied
title_en: Atrophied
title_ko: 위축
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Atrophied
source_revision: 442100
source_lastmod: '2026-11-28T13:55:59Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Conditions without sources
- Has status properties
- Bugs
- Conditions
uids:
- ABILITYSCORE_DEATH
- ABILITYSCORE_DEATH
---

# 위축 (Atrophied)

**위축**

- 영향받은 개체의 [능력치](../core-rules/abilities.md) 중 하나가 0으로 감소해 즉사한다.*[참고: 버그]*

## 기술 정보

UID

`ABILITYSCORE_DEATH`

[중첩 ID](../core-rules/conditions.md): `ABILITYSCORE_DEATH`

[추가 속성](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md)

## 비고

- 일부 캐릭터는 이 효과에 면역이며, 다음을 포함한다:
  - [문라이즈 탑 옥상](../locations/moonrise-towers-rooftop.md) 전투 중의 [케더릭 쏜](../creatures/ketheric-thorm.md)
  - [라파엘](../creatures/raphael.md)
  - [안수르](../creatures/ansur.md)

## 버그

- 능력치를 0으로 감소시키는 상태가 모두 위축을 통한 죽음을 일으키는 것은 아니다. 그럴 수 있는 상태는 다음과 같다:
  - [절대자의 잠식](absolute-consumption-stage-1.md)
  - [흡수한 지능](absorbed-intellect-stage-1.md)
  - [먹힌 지성](devoured-intellect.md)
  - [그녀의 목소리: 모든 것의 종말](her-voice-the-end-of-all.md)
  - [감염](infected.md)
  - [패혈](septic.md)
  - [근력 흡수](strength-drain-condition.md)
  - [타르키에이트의 쇠약](tharchiate-withering.md)
  - [떨리는 다리](trembling-legs.md)
- 즉, 능력치를 0으로 감소시킨 상태가 위 목록에 없으면 캐릭터는 위축으로 죽지 않는다. [능력치 흡수](../features/illithid-powers/ability-drain.md) 같은 다른 상태도 여전히 쓸모가 있는데, 능력치를 충분히 낮춰 두면 목록에 있는 상태를 마지막에 적용했을 때 위축이 발동하기 때문이다.
