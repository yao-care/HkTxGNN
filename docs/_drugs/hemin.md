---
layout: default
title: Hemin
parent: 僅模型預測 (L5)
nav_order: 434
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Hemin：預測新適應症為血小板減少性紫斑症 (Thrombocytopenic Purpura)（證據等級 L5）。原適應症：急性間歇性紫質症 (acute intermittent porphyria)"
monitor_inn: "Hemin"
predicted_indications: ["thrombocytopenic purpura", "hemophilia", "C1 inhibitor deficiency", "acquired coagulation factor deficiency", "serpinopathy with toxic serpin polymerization", "hereditary angioedema with C1Inh deficiency", "inherited thrombophilia", "symptomatic form of hemophilia in female carriers", "hereditary von Willebrand disease", "congenital factor XI deficiency"]
---

# Hemin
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

## Hemin：從急性間歇性紫質症到血小板減少性紫斑症
{: .text-alpha }

## 一句話總結

Hemin 原本用於治療急性間歇性紫質症 (acute intermittent porphyria)。
TxGNN 模型預測它可能對**血小板減少性紫斑症 (Thrombocytopenic Purpura)** 有效，
但目前**沒有臨床試驗**，也**沒有直接相關的文獻**支持這個方向，僅為模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 急性間歇性紫質症 (acute intermittent porphyria) |
| 預測新適應症 | 血小板減少性紫斑症 (Thrombocytopenic Purpura) |
| TxGNN 預測分數 | 0.9979 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

註：原適應症並非來自 TxGNN 模型（深度學習）的預測，香港許可證本身未載明核准適應症文字。

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Hemin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「血基質的作用為限制肝臟及/或骨髓中紫質的合成。此作用可能源於對 δ-胺基乙醯丙酸合成酶的抑制，該酵素為紫質/血基質生合成路徑的速率限制酵素。」英文原文："Heme acts to limit the hepatic and/or marrow synthesis of porphyrin. This action is likely due to the inhibition of δ-aminolevulinic acid synthetase, the enzyme which limits the rate of the porphyrin/heme biosynthetic pathway."（[DailyMed: Panhematin (hemin) prescribing information, Recordati Rare Diseases, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9984267a-4d57-4444-9bb5-16bca7dea691)，版本日期 2026-02-26；查閱日期 2026-11-19）。根據已知資訊，Hemin 可補充體內血基質 (heme) 池，並抑制肝臟 ALAS1 酵素，這是它用於急性間歇性紫質症的基礎。

Hemin 也可能誘導血基質加氧酶-1 (heme oxygenase-1)，理論上可能影響免疫或發炎路徑。但現有資料並未證實它與血小板減少性紫斑症之間有直接關聯，預測分數僅來自 TxGNN 模型（深度學習）的推論。

此外，排名前 10 的預測多屬凝血或補體相關疾病（如血友病、C1 抑制劑缺乏、血管性血友病），機轉上缺乏支持。這些分數來自 TxGNN 模型（深度學習），較可能反映模型學到的相關疾病之間的相似性，而非生物學證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

（備註：排名第 2 的預測「血友病」檢索到 3 篇文獻，但內容均為 givosiran 或急性肝型紫質症的研究，與 Hemin 用於血友病無關，因此未列入本表。）

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68135 | NORMOSANG CONCENTRATE FOR SOLUTION FOR INFUSION 250MG/10ML | 單一成分 | TALENT INTERNATIONAL TRADING (HK) LIMITED | 有效 |

<!-- licenses:end -->

持證商：TALENT INTERNATIONAL TRADING (HK) LIMITED

---

<!-- review:begin hk-lf-20261225-hemin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Hemin 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | hemin | 1 |
| 註冊證持有商 | TALENT INTERNATIONAL TRADING (HK) LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-hemin-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共查得 74 筆交互作用，以下為部分範例：
  - **嚴重 (Major)**：Ethinylestradiol、Estradiol、Conjugated estrogens、Butalbital、Amobarbital、Phenobarbital
  - **中度 (Moderate)**：Acetylsalicylic acid（阿斯匹靈）、Abciximab、Alteplase、Apixaban、Dipyridamole、Anagrelide、Antithrombin III 等抗凝血或抗血小板藥物

  多項中度交互作用屬於影響凝血或血小板功能的藥物，若用於血小板減少性疾病，需特別留意。

- **其他注意事項**：預測資料中提到，Hemin 輸注曾與短暫性凝血異常和血栓性靜脈炎相關。此點對凝血異常或血栓傾向的疾病尤其值得關注。

其餘警語與禁忌症資料不足，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 這項預測僅來自模型分數，沒有任何臨床試驗或直接相關文獻（證據等級 L5）。
- 缺乏機轉依據，且 Hemin 本身有凝血相關不良反應，用於血小板或凝血疾病有安全疑慮。

**若要推進需要：**
- 取得 Hemin 的詳細作用機轉資料，並評估與血小板減少性紫斑症的機轉關聯
- 進行系統性文獻回顧與前臨床研究，確認是否有任何支持證據
- 取得香港衛生署核准的仿單，確認警語、禁忌症與核准適應症
- 針對凝血與血栓風險進行專門的安全性評估
- 確認給藥途徑與劑型是否符合新適應症的需求

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Panhematin (hemin) prescribing information, Recordati Rare Diseases, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9984267a-4d57-4444-9bb5-16bca7dea691) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

