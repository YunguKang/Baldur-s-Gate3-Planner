---
id: cosmic-omen-of-weal
title_en: Cosmic Omen of Weal
title_ko: 길한 우주의 징조
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Cosmic_Omen_of_Weal
source_revision: 446410
source_lastmod: '2026-11-28T13:57:15Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- COSMICOMEN_WEAL
- COSMICOMEN
- Interrupt_CosmicOmen_Weal_Attack
- Interrupt_CosmicOmen_Weal_SavingThrow
---

# 길한 우주의 징조 (Cosmic Omen of Weal)

**길한 우주의 징조**

- [명중 굴림](../core-rules/attacks.md)과 [내성 굴림](../core-rules/saving-throws.md)에 1d6을 더하고 [능력 판정](../core-rules/abilities.md)에 +1d6 보너스를 부여하는 능력을 얻는다.

## 기술 정보

UID

`COSMICOMEN_WEAL`

[중첩 ID](../core-rules/conditions.md): `COSMICOMEN`

[추가 속성](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [DisablePortraitIndicator](technical/status-properties-disableportraitindicator.md)

## 반응: 길한 우주의 징조: 명중 굴림

[길한 우주의 징조: 명중 굴림](../features/actions/cosmic-omen-of-weal-attack-roll.md) (반응 + 우주의 징조)

[명중 굴림](../core-rules/attacks.md)에 +1d6 보너스를 더한다.

- 묻기
- UID `Interrupt_CosmicOmen_Weal_Attack`

## 반응: 길한 우주의 징조: 내성 굴림

[길한 우주의 징조: 내성 굴림](../features/actions/cosmic-omen-of-weal-saving-throw.md) (반응 + 우주의 징조)

[내성 굴림](../core-rules/saving-throws.md)에 +1d6 보너스를 더한다.

- 묻기
- UID `Interrupt_CosmicOmen_Weal_SavingThrow`

## 길한 우주의 징조의 출처

- [우주의 징조](../features/passive/cosmic-omen.md)

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `COSMICOMEN`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 길한 우주의 징조 | • [명중 굴림](../core-rules/attacks.md)과 [내성 굴림](../core-rules/saving-throws.md)에 1d6을 더하고 [능력 판정](../core-rules/abilities.md)에 +1d6 보너스를 부여하는 능력을 얻는다. |
| [흉한 우주의 징조](cosmic-omen-of-woe.md) | • [명중 굴림](../core-rules/attacks.md)과 [내성 굴림](../core-rules/saving-throws.md)에서 1d6을 빼는 능력을 얻는다. |
