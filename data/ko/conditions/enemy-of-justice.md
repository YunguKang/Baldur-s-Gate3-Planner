---
id: enemy-of-justice
title_en: Enemy of Justice
title_ko: 정의의 적
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Enemy_of_Justice
source_revision: 442786
source_lastmod: '2026-11-28T13:54:49Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without sources
- No stack ID
- No status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Bugs
- Conditions
uids:
- GB_GUARDKILLER
---

# 정의의 적 (Enemy of Justice)

**정의의 적**

- 경비병을 죽여 수배 중이다. 아군 경비병이 발견 즉시 공격한다.

## 기술 정보

UID

`GB_GUARDKILLER`

[지속 시간 감소](../core-rules/conditions.md): N/A

[추가 속성](../core-rules/conditions.md): [IgnoreResting](technical/status-properties-ignoreresting.md)

## 비고

- [변장](disguise-self-condition.md)은 경비병이 이 상태의 캐릭터를 공격하지 못하게 한다.
- 이 상태는 죽인 경비병이 속한 세력만 적대하게 만들며, 새 막이 시작될 때(1막에서 2막, 또는 2막에서 3막) 사라진다.
- 캐릭터가 [광기의 왕관](../spells/level-2/crown-of-madness.md) 등으로 강제로 경비병을 죽이게 된 경우에도 이 상태를 받는다.
- 이 상태는 사망 시 제거되며, 이후 [소생](../spells/level-3/revivify.md)이나 [위더스](../creatures/withers.md)의 부활을 받아도 돌아오지 않는다.

## 버그

- "목격자" 경비병이 남아 있지 않은데도, 상태가 발생한 막에서 캐릭터에게 영구적으로 남을 수 있다.
