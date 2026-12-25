---
layout: default
title: Halometasone
parent: 僅模型預測 (L5)
nav_order: 432
drugbank_id: DB13728
evidence_level: L5
indication_count: 10
monitor_inn: "HALOMETASONE"
predicted_indications: ["primary cutaneous T-cell lymphoma", "polyp of vocal cord", "polyp of middle ear", "uterine polyp", "polyp of external auditory canal", "polyp of frontal sinus", "polyp of ureter", "fibroepithelial polyp", "polyp of vulva", "neoplastic polyp"]
last_modified_at: 2026-11-24
description: "Halometasone：預測新適應症為原發性皮膚 T 細胞淋巴瘤（證據等級 L5）。原適應症：許可證資料未記載核准適應症文字"
---

# Halometasone
{: .fs-9 }

證據等級: **L5** | 預測適應症: **10** 個
{: .fs-6 .fw-300 }

---

## 目錄
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## 藥師評估報告

</div>

## Halometasone：從外用皮膚類固醇適應症到原發性皮膚 T 細胞淋巴瘤
{: .text-alpha }

## 一句話總結

Halometasone 是一種強效外用皮質類固醇，在香港以乳膏劑型上市，但目前取得的許可證資料中沒有記載核准適應症文字。
TxGNN 模型預測它可能對**原發性皮膚 T 細胞淋巴瘤 (primary cutaneous T-cell lymphoma)** 有效。
目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 許可證資料未記載核准適應症文字 |
| 預測新適應症 | 原發性皮膚 T 細胞淋巴瘤 |
| TxGNN 預測分數 | 0.9962 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

目前缺乏 Halometasone 詳細的作用機轉資料。已知它是強效外用皮質類固醇，這類藥物一般透過糖皮質素受體發揮抗發炎作用，並可能對淋巴細胞有促凋亡效果。

同等強度的外用類固醇（例如 clobetasol）已被用於早期蕈樣肉芽腫（斑片期與斑塊期），這是最常見的原發性皮膚 T 細胞淋巴瘤。因此從藥物類別來看，這個預測有一定的推論基礎。

需要強調的是，這只是類別層級的推論。目前沒有 Halometasone 專屬的臨床試驗或文獻，0.996 的高分是模型預測，並不等同臨床證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66743 | HALOMET CREAM 0.05% W/W | 單一成分 | EUROPHARM LAB CO LTD | 有效 |
| HK-48330 | HALOMETASONE CREAM 0.05% (BRIGHT FUTURE) | 單一成分 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL… | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-halometasone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Halometasone 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | halometasone | 1 |
| 有效成分組合（註冊名單原文） | halometasone monohydrate | 1 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 1 |
| 註冊證持有商 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL LABORATORIES LIMITED | 1 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-halometasone-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 其他模型預測結果

TxGNN 另預測了多個與「息肉」相關的疾病，分數都在 0.9956 以上，但同樣沒有任何臨床試驗或文獻支持，且機轉上多半缺乏合理連結。

| 預測疾病 | TxGNN 分數 | 評估 |
|---------|-----------|------|
| 聲帶息肉 | 0.9958 | 無明確機轉連結；外用皮膚類固醇無法送達該部位 |
| 中耳息肉 | 0.9957 | 連結薄弱且屬推測；無中耳使用證據 |
| 子宮息肉 | 0.9957 | 無合理機轉連結 |
| 外耳道息肉 | 0.9956 | 連結薄弱且屬推測；劑型非耳用 |
| 額竇息肉 | 0.9956 | 僅為類別層級推論（鼻用類固醇用於鼻息肉），無本藥資料 |
| 輸尿管息肉 | 0.9956 | 無合理機轉連結 |
| 纖維上皮性息肉 | 0.9956 | 一般以切除處理，類固醇非公認療法 |
| 外陰息肉 | 0.9956 | 間接關聯而已 |
| 腫瘤性息肉 | 0.9956 | 無可信機轉連結 |

這些分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據，證據等級皆為 L5，建議 Hold。

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測都只有模型分數，沒有任何直接研究該疾病的臨床試驗或文獻，證據等級為 L5。
- 原發性皮膚 T 細胞淋巴瘤雖有類別層級的合理性，但仍屬研究假說，且缺乏 Halometasone 本身的機轉與安全性資料。

**若要推進需要：**
- 取得香港仿單，確認核准適應症、警語與禁忌症。
- 補充 Halometasone 的作用機轉資料。
- 系統性搜尋 Halometasone 或同級外用類固醇用於早期蕈樣肉芽腫的臨床試驗與文獻。
- 評估外用劑型與皮膚病灶的給藥途徑相容性。
- 息肉類預測建議不再優先考慮，除非出現新的支持證據。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

