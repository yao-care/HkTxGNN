---
layout: default
title: Agomelatine
parent: 僅模型預測 (L5)
nav_order: 29
evidence_level: L5
indication_count: 7
monitor_inn: "AGOMELATINE"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia", "neurotic disorder", "Ohdo syndrome and variants", "ligneous conjunctivitis", "blepharophimosis - intellectual disability syndrome, Ohdo type", "Keppen-Lubinsky syndrome"]
last_modified_at: 2026-11-24
description: "Agomelatine：預測新適應症為嬰兒良性陣發性斜頸 (benign paroxysmal torticollis of infancy)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Agomelatine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **7** 個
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

## Agomelatine：褪黑激素 MT1/MT2 受體促效劑與 5-HT2C 拮抗劑 → 嬰兒良性陣發性斜頸 (benign paroxysmal torticollis of infancy)
{: .text-alpha }

## 一句話總結

Agomelatine 是一種作用於褪黑激素受體與血清素受體的藥物。
TxGNN 模型預測它可能對**嬰兒良性陣發性斜頸 (benign paroxysmal torticollis of infancy)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 嬰兒良性陣發性斜頸 (benign paroxysmal torticollis of infancy) |
| TxGNN 預測分數 | 0.9996 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Agomelatine 作用機轉（非官方翻譯）：「褪黑激素受體致效劑；血清素2c（5-HT2c）受體拮抗劑」。英文原文："Melatonin receptor agonist; Serotonin 2c (5-HT2c) receptor antagonist"（[ChEMBL CHEMBL10878 (agomelatine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL10878)，CC BY-SA 3.0；查閱日期 2026-11-19）。藥理資料顯示，Agomelatine 與褪黑激素 MT1、MT2 受體及血清素 5-HT2A、5-HT2B、5-HT2C 受體有交互作用，臨床上用於重度憂鬱症。

嬰兒良性陣發性斜頸是發生於嬰幼兒的陣發性疾病，屬偏頭痛譜系，與成人憂鬱症在病程與族群上差異很大。就目前彙整的資料而言，無法建立 Agomelatine 的受體作用與此疾病之間具說服力的機轉關聯。

因此，這個高分預測應視為待驗證的假說，不能視為有效的證據。此外，此疾病的患者為嬰幼兒，若要考慮使用，兒童安全性是首要問題。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-59904 | VALDOXAN TAB 25MG | 單一成分 | SERVIER HONG KONG LIMITED | 有效 |
| HK-67815 | AGOMELATINE TEVA TABLETS 25MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-agomelatine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Agomelatine 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | agomelatine | 1 |
| 有效成分組合（註冊名單原文） | agomelatine (as urea) | 1 |
| 註冊證持有商 | SERVIER HONG KONG LIMITED | 1 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-agomelatine-1 -->

## 安全性考量

- **藥物交互作用**：本報告彙整的資料中僅有藥理標靶資料，未見具體藥物間交互作用的分級資訊。已知 Agomelatine 作用的標靶包括 5-HT2A、5-HT2B、5-HT2C、MT1 與 MT2 受體。

其他警語與禁忌症，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測只有模型分數，沒有任何臨床試驗或文獻直接研究這個疾病，證據等級為 L5。
- 作用機轉資料缺漏，且藥物的已知作用與此嬰幼兒疾病之間缺乏明確關聯。

**若要推進需要：**
- 補齊 Agomelatine 的作用機轉資料，並評估與此疾病病理機轉（如離子通道、偏頭痛譜系）的關聯
- 搜尋並評估是否有任何針對嬰兒良性陣發性斜頸的藥物治療研究
- 取得香港原廠仿單的警語與禁忌症，並評估兒童族群的安全性
- 若上述評估皆有支持，再考慮前臨床或機轉研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL10878 (agomelatine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL10878) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

