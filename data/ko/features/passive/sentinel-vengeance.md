---
id: sentinel-vengeance
title_en: 'Sentinel: Vengeance'
title_ko: "파수꾼: 복수"
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Sentinel:_Vengeance
source_revision: 433104
source_lastmod: '2026-11-28T13:22:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Bugs
- Passive features
uids:
- Sentinel_Attack
- Interrupt_Sentinel
---

# 파수꾼: 복수 (Sentinel: Vengeance)

**파수꾼: 복수**는 [파수꾼](../../feats/feats.md) 재주가 부여하는 [지속 효과 특성](../../core-rules/passive-feature.md)/반응이다. 자신의 근접 범위 안에서 아군을 공격하는 적을 공격할 수 있게 해 준다.

## 설명

근접 범위 안의 적이 아군을 공격하면 [반응](../../core-rules/resources.md)을 사용해 그 적에게 무기 공격을 할 수 있습니다.

## 기술 정보

UID

`Sentinel_Attack`

속성 플래그: Highlighted

## 반응: 파수꾼

파수꾼 (반응)

아군이 근처의 크리처에게 공격받으면 공격자를 칠 수 있습니다.

- 대상: 근처의 적 하나
- 묻기
- UID `Interrupt_Sentinel`

## 습득 방법

재주로 부여: [파수꾼](../../feats/feats.md)

사용하는 크리처:

- [블라이스](../../creatures/blythe.md), [시리안](../../creatures/cirian.md), [데리시아](../../creatures/derysia.md), [에니](../../creatures/eni.md), [페오나](../../creatures/feona.md), [퍼스티언](../../creatures/fustian.md), [글리리아](../../creatures/glyria.md), [수집광 메레곤](../../creatures/hoarding-merregon.md), [케보 포그](../../creatures/kevo-phogge.md), [루크](../../creatures/luke.md), [맬리스](../../creatures/malice.md), [메레곤 군단병](../../creatures/merregon-legionnaire.md), [미치아](../../creatures/mitchia.md), [노브 슈모즈](../../creatures/nov-shmoz.md), [라이크](../../creatures/rycke.md), [스폴더](../../creatures/spaulder.md), [복수심에 찬 메레곤](../../creatures/vengeful-merregon.md)

## 비고

- 적의 공격 대상이 된 아군에게는 파수꾼 재주가 없어야 한다. 이 내용은 이 특성의 설명에는 없지만, 이 지속 효과를 부여하는 [파수꾼](../../feats/feats.md) 재주의 설명에는 나와 있다.
- 플레이어 캐릭터 A와 B가 (우선권 순서상) 전투에서 동시에 활성화되어 있고 캐릭터 A에게 파수꾼 재주가 있다면, 캐릭터 B는 캐릭터 A 가까이에 있는 적이 [기회 공격](opportunity-attack.md)을 하도록 유도해 파수꾼: 복수 공격을 발동시킬 수 있다. 캐릭터 A는 이 공격에 [추가 공격](extra-attack.md)도 받을 수 있다.
- *파수꾼: 복수*는 쌍수 무기 공격이 켜져 있으면 양손의 무기로 공격한다.
  - 캐릭터가 자기 턴 *밖에서* 반응 공격을 쓰면 양손의 무기로 공격한다.
  - 캐릭터가 자기 턴 *중에* 반응 공격을 쓰면(위 예시의 캐릭터 A) 두 번 공격하려면 추가 행동이 남아 있어야 한다. 그러므로 예상되는 반응 공격에 대비해 추가 행동을 아껴 두는 편이 좋을 수 있다.
- *기회 공격*과 달리 *파수꾼: 복수* 공격은 원거리 무기를 들고 있어도 발동한다.
- [파수꾼: 속박](sentinel-snare.md)은 이 공격에 적용되지 않으며, 이 공격에 맞은 적은 여전히 이동할 수 있다. 이를 이용해 파수꾼 재주를 가진 적에게 발이 묶이는 일을 피할 수 있다.
- 다른 파수꾼 재주는 야생 변신한 드루이드에게 적용되지만, 이 특성은 무기를 드는 야생 변신 형상인 공기, 화염, 물 미르미돈에만 적용된다.

## 버그

- 설명에는 무기 공격을 한다고 적혀 있고 무기를 드는 야생 변신 형상에서만 작동하지만, 야생 변신하지 않은 크리처가 무기를 들고 있어야 한다는 제한은 없다. 비무장 캐릭터는 비무장 공격을 한다.
