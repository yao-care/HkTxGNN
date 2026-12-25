---
layout: default
title: Atrasentan
parent: 僅模型預測 (L5)
nav_order: 83
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Atrasentan：預測新適應症為閉經 (Amenorrhea)（證據等級 L5）。原適應症：香港許可證未載明適應症文字（國際上已核准用於降低成人原發性 IgA 腎病變的蛋白尿）"
monitor_inn: "ATRASENTAN"
predicted_indications: ["amenorrhea (disease)"]
---

# Atrasentan
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Atrasentan：閉經 (Amenorrhea)
{: .text-alpha }

## 一句話總結

Atrasentan 是一種選擇性內皮素 A 受體（ETA）拮抗劑，目前已在香港取得許可證上市（商品名 Vanrafia）。
TxGNN 模型預測它可能對**閉經 (Amenorrhea)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未載明適應症文字（國際上已核准用於降低成人原發性 IgA 腎病變的蛋白尿） |
| 預測新適應症 | 閉經 (Amenorrhea) |
| TxGNN 預測分數 | 0.9964 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Atrasentan 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Atrasentan 是一種 ET A 受體拮抗劑（Ki = 0.034 nM），對 ET A 受體的選擇性比對 B 型內皮素受體（Ki = 63.3 nM）高出 >1800 倍。內皮素（ET）-1 被認為經由 ET A R 參與 IgAN 的致病機轉。」英文原文："Atrasentan is an ET A receptor antagonist (Ki = 0.034 nM) with >1800-fold selectivity for the ET A receptor compared to the endothelin type B receptor (Ki = 63.3 nM). Endothelin (ET)-1 is thought to contribute to the pathogenesis of IgAN via the ET A R."（[DailyMed: Vanrafia (atrasentan) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9a7e7f85-bfd0-44a0-beda-3bcfa8215c64)，版本日期 2026-06-12；查閱日期 2026-11-19）。不過，根據藥理學資料，Atrasentan 是選擇性的內皮素 A 受體（ETA，基因 EDNRA）拮抗劑，對 ETB 受體也有作用紀錄，並在 29 種受體的篩選中顯示很少的非特異性拮抗。它原先曾評估用於非小細胞肺癌與前列腺癌（未成功）及糖尿病腎病變，最終於 2025 年 4 月獲 FDA 核准用於 IgA 腎病變，之後中國 NMPA 也跟進核准。

從機轉推測，內皮素訊號會影響血管張力以及卵巢、子宮的功能，因此阻斷 ETA 理論上可能影響月經調節。但這個推論屬於推測，尚未被驗證。閉經成因複雜（下視丘、腦下垂體、卵巢、子宮、懷孕等），單一機轉難以解釋，理由偏弱。

此外，內皮素受體拮抗劑這類藥物帶有胚胎-胎兒毒性警語，若用於生殖相關情境，需格外謹慎。高預測分數來自 TxGNN 模型（深度學習），可能只反映模型從相關疾病之間學到的相似性，並不代表真正的生物或臨床證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

<!-- review:begin hk-lt-20261225-atrasentan-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Atrasentan 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04573478](https://clinicaltrials.gov/study/NCT04573478) | Atrasentan in Patients With IgA Nephropathy | Phase 3 | Active Not Recruiting | 404 | Princess Margaret Hospital · The University of Hong Kong · Yan Chai Hospital，另有 1 間 | 2020-12-11 – 2028-04-14 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-atrasentan-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68976 | VANRAFIA FILM-COATED TABLETS 0.75MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-atrasentan-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Atrasentan 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | atrasentan (as hydrochloride) | 1 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-atrasentan-1 -->

## 安全性考量

- **藥物交互作用／藥理資訊**：已查詢的資料僅顯示其藥理標靶為 ETA 受體與 ETB 受體，並無具體藥物間交互作用紀錄。
- **類別性警示**：內皮素受體拮抗劑類藥物具胚胎-胎兒毒性警語，若考慮用於生殖相關適應症，需特別評估。

其餘警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高（0.9964），但沒有任何臨床試驗或文獻佐證，證據等級僅為 L5。
- 閉經病因多元，機轉連結偏推測；且此類藥物有胚胎-胎兒毒性疑慮，風險效益尚不明確。

**若要推進需要：**
- 取得香港仿單的警語與禁忌症，完成安全性篩選
- 補充詳細的作用機轉資料（MOA）
- 進行文獻回顧與前臨床研究，檢驗內皮素 ETA 阻斷與月經調節之間的關聯
- 釐清目標閉經類型（如下視丘性、卵巢性等）及可行的用藥族群
- 評估胚胎-胎兒毒性風險與避孕管理等防護措施

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Vanrafia (atrasentan) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9a7e7f85-bfd0-44a0-beda-3bcfa8215c64) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

