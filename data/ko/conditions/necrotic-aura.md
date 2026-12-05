---
id: necrotic-aura
title_en: Necrotic Aura
title_ko: 사령 오라
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Necrotic_Aura
source_revision: 444105
source_lastmod: '2026-11-28T13:56:14Z'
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
- ORI_GALE_NECROTICAURA
- RESURRECTING
---

# 사령 오라 (Necrotic Aura)

**사령 오라**

- 게일이 사령 에너지를 내뿜는다. 주변 크리처는 턴마다 1d4 [사령](../core-rules/damage-types/necrotic.md) 피해를 받는다.

## 기술 정보

UID

`ORI_GALE_NECROTICAURA`

[중첩 ID](../core-rules/conditions.md): `RESURRECTING`

[중첩 우선순위](../core-rules/conditions.md): 1

[추가 속성](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 상태: 괴사

**[괴사](necrosis.md)**

반경: 4 m (13 ft)

- 게일이 사령 에너지를 내뿜는다. 크리처는 턴마다 1~4 [사령](../core-rules/damage-types/necrotic.md) 피해를 받는다.

## 사령 오라의 출처

- [게일](../creatures/gale.md)은 [사망](dead.md) 상태일 때 이 상태를 가진다

## 버그

- 게일이 (사망이 아닌) [쓰러짐](downed.md) 상태에서 [소생](../spells/level-3/revivify.md), [소생 두루마리](../items/consumables/scroll-of-revivify.md), [진정한 부활 두루마리](../items/consumables/scroll-of-true-resurrection.md)로 되살아나면, 살아 있는데도 전투 중 자신의 다음 턴 시작 시(전투 중이 아니면 6초 후) 사령 오라를 받는다. 스크립트가 잘못 작성된 탓일 수 있다. `GLO_Origin_Gale_Death` 참고
