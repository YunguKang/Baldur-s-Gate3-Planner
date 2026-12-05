---
id: shadow-infusion-accursed-spectre
title_en: Shadow Infusion (Accursed Spectre)
title_ko: 그림자 주입 (저주받은 유령)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Shadow_Infusion_(Accursed_Spectre)
source_revision: 447810
source_lastmod: '2026-11-28T13:57:03Z'
retrieved: '2026-12-02'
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
- Conditions with shared stack IDs
- Conditions
uids:
- SHADOWINFUSION_SPECTER
- SHADOWINFUSION
---

# 그림자 주입 (저주받은 유령) (Shadow Infusion (Accursed Spectre))

**그림자 주입**

- 그림자의 다른 크리처와 가까이 있다. 저주받은 유령이 그림자 분열 반응을 얻었다.

## 기술 정보

UID

`SHADOWINFUSION_SPECTER`

[중첩 ID](../core-rules/conditions.md): `SHADOWINFUSION`

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md)

## 부여:

- **[그림자 분열](../features/actions/splinter-shadow.md) (반응)**: [광휘 피해](https://bg3.wiki/wiki/Radiant_damage)를 주지 않는 근접 공격을 받으면, 자신의 일부를 떼어내 그림자에서 새로운 분신을 스폰한다.

## 버그

- 이 상태의 설명에는 [바로 네 뒤에](../features/actions/right-behind-you.md) 반응을 제공한다고 잘못 적혀 있다. 실제로는 그렇지 않으며, 대신 [그림자 분열](../features/actions/splinter-shadow.md) 반응을 제공한다.

## 중첩 ID가 같은 상태

다음은 [중첩 ID가](../core-rules/conditions.md) `SHADOWINFUSION`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 그림자 주입 | • 그림자의 다른 크리처와 가까이 있다. 저주받은 유령이 그림자 분열 반응을 얻었다. |
| [그림자 주입](shadow-infusion-hound-of-ill-omen.md) | • 그림자의 다른 크리처와 가까이 있다. 흉조의 사냥개가 바로 네 뒤에 반응을 얻었다. |
