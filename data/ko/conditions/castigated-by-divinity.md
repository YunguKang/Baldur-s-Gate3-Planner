---
id: castigated-by-divinity
title_en: Castigated By Divinity
title_ko: 신성의 징벌
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Castigated_By_Divinity
source_revision: 442342
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Legacy condition section
- Has status groups
- Has tick type
- Has status properties
- Conditions
uids:
- LOW_STORMSHORETABERNACLE_GODCURSED
- LOW_STORMSHORETABERNACLE_GODCURSED
---

# 신성의 징벌 (Castigated By Divinity)

**신성의 징벌**

- 영향을 받은 개체는 모욕당해 성난 신들에게 저주받았다. 의식 불명이 되면 즉시 죽는다. 게다가 죽을 때 노한 신의 무시무시한 사절이 개체의 시체에서 소환된다.

[저주](technical/cursed-status-group.md)

## 기술 정보

UID

`LOW_STORMSHORETABERNACLE_GODCURSED`

[중첩 ID](../core-rules/conditions.md): `LOW_STORMSHORETABERNACLE_GODCURSED`

[상태 그룹](../core-rules/status-groups.md): [SG_Cursed](https://bg3.wiki/wiki/SG_Cursed)

[지속 시간 감소](../core-rules/conditions.md): N/A

[추가 속성](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [IgnoreResting](technical/status-properties-ignoreresting.md)

## 신성의 징벌의 출처

- [스톰쇼어 성막](../locations/stormshore-tabernacle.md) 지하실의 봉헌함[1]에서 아이템을 하나라도 약탈
- [험블토스 주임 사제](../creatures/humbletoes.md) 살해

## 비고

- 캐릭터가 [찬란한 축성](anointed-in-splendour.md)을 받은 상태라면 이 상태가 그것을 대체하지만, 나중에 언제든 다시 받을 수 있다.
- 상자에서 활동 중인 파티원의 소지품으로 아이템을 직접 옮길 때만 이 상태가 부여된다.[2]
- *"노한 신의 무시무시한 사절"*은 저주받은 캐릭터에 따라 [데바](../creatures/deva.md), [진니](../creatures/djinni.md), [캠비온](../creatures/cambion-creature.md) 중 하나다:
  - [클레릭](../classes/cleric.md)이 아닌 경우 적은 데바다.[3]
  - 클레릭인 경우 적의 유형은 섬기는 [신](../lore/deities.md)에 따라 달라진다:
    - 선한 신[4] – **데바**
    - 중립 신[5] –**진니**
    - 악한 신[6] –**캠비온**
- 저주받은 캐릭터가 죽거나 [저주 해제](../spells/level-3/remove-curse.md) 또는 [상급 회복](../spells/level-5/greater-restoration.md)으로 치료되면 적 하나가 생성된다. 치유받거나, [짧은 휴식](../core-rules/resting.md)이나 [긴 휴식](../core-rules/resting.md)을 취하거나, 죽으면 적 둘이 생성된다.[*확인 필요*]
- 주변 캐릭터들이 소환된 적에게 적대적이 되어 파티의 임시 아군이 될 수 있다.[7] 소환수를 죽이면 여전히 경험치를 얻으며, 이런 식으로 NPC 아군이 죽어도 파티는 페널티를 받지 않는다.

## 각주 및 참고 자료

1. ↑ 저주는 아이템이 아니라 상자에 걸려 있다. 파티 소지품의 아무 아이템이나 상자에 넣었다가 다시 꺼내도 발동한다.
2. ↑ 활동 중인 파티에 없는 동료의 소지품으로 보내거나, 아이템을 바닥으로 끌어다 놓거나 상자를 파괴한 뒤 바닥에서 주우면 안전하게 가져갈 수 있다.
3. ↑ 패치 이전에는 이 저주로 데바를 소환하는 것이 데바가 지닌 강력한 [데바 철퇴](../equipment/weapons/deva-mace.md)를 얻는 흔한 방법이었다.
4. ↑ 바하무트, 코렐론 라레시안, 일리스트레이, 갈 글리터골드, 일메이터, 라센더, 미엘리키, 모라딘, 미스트라, 셀루네, 샤 ([나이트송](../creatures/aylin.md)을 해방한 경우. 이 목록에서 유일하게 선하지 않은 신), 티모라, 티르, 욘달라
5. ↑ 템퍼스, 헬름, 켈렘보르, 오그마
6. ↑ 그럼쉬, 라두게르, 롤스, 샤 (나이트송을 죽인 경우), 티아마트, 탈로스, 블라키스
7. ↑ 불주먹 대원과 그들의 강철 감시자도 포함된다.
