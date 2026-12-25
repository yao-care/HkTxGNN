---
layout: default
title: Vasopressin
parent: 僅模型預測 (L5)
nav_order: 928
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "VASOPRESSIN"
predicted_indications: ["congenital prothrombin deficiency", "drug-induced osteoporosis"]
description: "Vasopressin：預測新適應症為先天性凝血酶原缺乏症 (Congenital Prothrombin Deficiency)（證據等級 L5）."
---

# Vasopressin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Vasopressin：從（原適應症未載明）到先天性凝血酶原缺乏症
{: .text-alpha }

## 一句話總結

Vasopressin（血管加壓素）在香港已有上市許可，但目前整理的資料中未載明其核准適應症。
TxGNN 模型預測它可能對**先天性凝血酶原缺乏症 (Congenital Prothrombin Deficiency)** 有效，
但目前**沒有臨床試驗**，僅有 **3 篇文獻**，且內容多與去氨加壓素（desmopressin）相關，屬於間接證據。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 預測新適應症 | 先天性凝血酶原缺乏症 (Congenital Prothrombin Deficiency) |
| TxGNN 預測分數 | 0.9963 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Vasopressin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Vasopressin 藉由與血管平滑肌上之 V 1 受體結合而引起血管收縮，該受體與 Gq/11-磷脂酶 C-磷脂醯肌醇三磷酸路徑偶聯，導致細胞內鈣離子釋放。此外，vasopressin 經由刺激與腺苷酸環化酶偶聯之 V 2 受體而產生抗利尿作用。」英文原文："Vasopressin causes vasoconstriction by binding to V 1 receptors on vascular smooth muscle coupled to the Gq/11-phospholipase C-phosphatidyl-inositol-triphosphate pathway, resulting in the release of intracellular calcium. In addition, vasopressin stimulates antidiuresis via stimulation of V 2 receptors which are coupled to adenyl cyclase."（[DailyMed: Vasostrict (vasopressin) prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1147beb-743e-4c62-8927-91192447f8b8)，版本日期 2026-04-21；查閱日期 2026-11-19）。Vasopressin 的相關文獻多半談的是其 V2 選擇性類似物去氨加壓素（DDAVP）。DDAVP 透過 V2 受體促使內皮細胞釋放儲存的第八凝血因子（FVIII）與血管性血友病因子（vWF），因此在 FVIII、FV 缺乏等狀態有合理的機轉依據。

然而，先天性凝血酶原（第二凝血因子）缺乏症並不屬於上述機轉可直接涵蓋的範圍，目前沒有已建立的機轉證據顯示 vasopressin 能改善凝血酶原缺乏。分數 0.9963 來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。因此這個預測應視為待驗證的假說。

另外，檢索到的文獻研究對象是 desmopressin 而非 vasopressin 本身，不能直接推論 vasopressin 的療效。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [21115138](https://pubmed.ncbi.nlm.nih.gov/21115138/) | 2011 | Review | Autoimmunity Reviews | 後天性血友病 A 的診斷、病因、臨床表現與治療選項回顧；病因為針對 FVIII 的自體抗體 |
| [2607619](https://pubmed.ncbi.nlm.nih.gov/2607619/) | 1989 | Case report | Rinsho Ketsueki | 1 例 43 歲男性先天性 FV、FVIII 合併缺乏，使用 DDAVP 治療（研究藥物為 desmopressin） |
| [1942544](https://pubmed.ncbi.nlm.nih.gov/1942544/) | 1991 | Case report | Rinsho Ketsueki | 1 例 25 歲孕婦先天性 FV、FVIII 合併缺乏，以 FVIII 濃縮製劑替代治療下完成剖腹產 |

這些文獻均未直接探討凝血酶原缺乏症，也未直接評估 vasopressin。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-07904 | PITRESSIN INJ 20U/ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

製造商為 PFIZER CORPORATION HONG KONG LIMITED（狀態見上表）。

<!-- review:begin hk-lic-20261201s-vasopressin-1 -->

> **查核更正（2026-12-01）**：原文為「PFIZER CORPORATION HONG KONG LIMITED，狀態為有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-vasopressin-1 -->

---

<!-- review:begin hk-lf-20261225-vasopressin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Vasopressin 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | vasopressin | 1 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-vasopressin-1 -->

## 安全性考量

- **藥物交互作用**：已查得 100 筆交互作用紀錄，以下為部分主要項目：
  - **嚴重 (Major)**：Dolasetron、Cisapride、Papaverine、Macimorelin
  - **中度 (Moderate)**：Famotidine、Epinephrine、Loperamide、Chlorpropamide、Clarithromycin、Levofloxacin、Ondansetron、Granisetron、Palonosetron、Promethazine、Cilostazol、Heparin 等
  - **輕微 (Minor)**：Metronidazole

其他警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有任何臨床試驗，文獻僅為間接證據（且研究藥物為 desmopressin），機轉上也缺乏支持 vasopressin 對凝血酶原缺乏的依據。TxGNN 分數高但證據僅達 L4。
- 另一個預測適應症「藥物引起的骨質疏鬆」僅有模型預測（L5），無任何研究支持，同樣建議 Hold。

**若要推進需要：**
- 補齊 vasopressin 的作用機轉資料（MOA）
- 取得香港仿單，確認核准適應症、警語與禁忌症
- 針對凝血酶原缺乏症，進行 vasopressin（而非 desmopressin）的機轉或前臨床研究
- 釐清 vasopressin 與 desmopressin 的差異，評估文獻證據是否可外推
- 評估與 QT 延長相關藥物（如 dolasetron、cisapride）等嚴重交互作用的風險管理

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Vasostrict (vasopressin) prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1147beb-743e-4c62-8927-91192447f8b8) |
| 2026-12-01 | 「PFIZER CORPORATION HONG KONG…」→「PFIZER CORPORATION HONG KONG…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

