---
layout: default
title: Isoniazid
parent: 僅模型預測 (L5)
nav_order: 488
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Isoniazid：預測新適應症為結膜炎 (Conjunctivitis)（證據等級 L5）。原適應症：肺結核 (Pulmonary Tuberculosis)"
monitor_inn: "ISONIAZID"
predicted_indications: ["conjunctivitis"]
---

# Isoniazid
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

## Isoniazid：從肺結核到結膜炎
{: .text-alpha }

## 一句話總結

Isoniazid（異煙肼）是經典的抗結核藥物，原本用於肺結核治療。
TxGNN 模型預測它可能對**結膜炎 (Conjunctivitis)** 有效，但目前**沒有臨床試驗**，僅有 **12 篇文獻**，且多為個案報告或與結核相關的眼部病例，證據偏弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 肺結核 (Pulmonary Tuberculosis) |
| 預測新適應症 | 結膜炎 (Conjunctivitis) |
| TxGNN 預測分數 | 0.9936 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

Isoniazid 是具殺菌作用的抗分枝桿菌藥物，一般認為其作用是抑制分枝菌酸（mycolic acid）的合成。根據美國 FDA 核准的 Isoniazid 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Isoniazid 可抑制分枝菌酸的合成，分枝菌酸是細菌細胞壁的必要成分。在治療濃度下，isoniazid 對活躍生長中的細胞內及細胞外結核分枝桿菌（Mycobacterium tuberculosis）具有殺菌作用。」英文原文："Isoniazid inhibits the synthesis of mycoloic acids, an essential component of the bacterial cell wall. At therapeutic levels isoniazid is bactericidal against actively growing intracellular and extracellular Mycobacterium tuberculosis organisms."（[DailyMed: isoniazid prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6dab7b7b-a3a9-47ef-b423-134bc6970d8b)，版本日期 2026-09-04；查閱日期 2026-11-19）。

它與結膜炎的關聯僅限於**結核相關的眼部疾病**，例如結核引起的泡疹性角結膜炎（phlyctenular keratoconjunctivitis，對分枝桿菌抗原的過敏反應）以及原發性結膜結核。在這些情況下，益處來自治療或預防底層的結核感染，而不是對結膜炎本身有直接作用。

另有個案描述 BCG 相關的反應性關節炎使用 isoniazid 後改善，但這是間接證據，也不是結膜炎的結果。部分檢索到的文獻（如全身用藥的眼部副作用、毒性表皮壞死溶解症）談的是不良反應，而非治療效益。因此 0.9936 的 TxGNN 分數只是計算預測，**無法證明**它對一般細菌性、病毒性或過敏性結膜炎有效。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

下表依研究類型排序，列出最相關的 10 篇（皆非 RCT）。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [14253168](https://pubmed.ncbi.nlm.nih.gov/14253168/) | 1965 | 世代／預防研究 | Am Rev Respir Dis | 阿拉斯加愛斯基摩人泡疹性角結膜炎的 isoniazid 預防研究 |
| [33607832](https://pubmed.ncbi.nlm.nih.gov/33607832/) | 2021 | 個案報告 | Medicine | 兒童原發性鼻竇結核合併泡疹性角結膜炎 |
| [14089390](https://pubmed.ncbi.nlm.nih.gov/14089390/) | 1964 | 個案報告 | Arch Ophthalmol | 原發性結膜結核 |
| [10084171](https://pubmed.ncbi.nlm.nih.gov/10084171/) | 1999 | 個案報告 | Rev Rhum (Engl Ed) | BCG 膀胱灌注後的難治性關節病變，isoniazid 有幫助 |
| [12226788](https://pubmed.ncbi.nlm.nih.gov/12226788/) | 2002 | 個案報告 | Dtsch Med Wochenschr | BCG 相關慢性反應性關節炎，併有結膜炎 |
| [10084173](https://pubmed.ncbi.nlm.nih.gov/10084173/) | 1999 | 個案報告／回顧 | Rev Rhum (Engl Ed) | BCG 膀胱灌注後多發性關節炎，一例報告並回顧 26 例 |
| [8136810](https://pubmed.ncbi.nlm.nih.gov/8136810/) | 1993 | 病例系列 | Rev Rhum (Ed Fr) | 4 例膀胱癌 BCG 灌注後的多發性關節炎 |
| [10641112](https://pubmed.ncbi.nlm.nih.gov/10641112/) | 1999 | 病例報告 | Oftalmologia | 28 例結核性角結膜炎，多數結核菌素皮膚試驗陽性 |
| [1363080](https://pubmed.ncbi.nlm.nih.gov/1363080/) | 1992 | Review | Optom Clin | 全身用藥的眼部副作用（涉及不良反應，非療效） |
| [5103251](https://pubmed.ncbi.nlm.nih.gov/5103251/) | 1971 | 未分類 | Ann Oculist | isoniazid 局部治療眼結核 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-63429 | ISONIAZID POWDER | 單一成分 | DRUG PROCUREMENT & CLINIC SERVICE DIVISION OF THE DRUG OFFICE, DEPARTM… | 有效 |
| HK-38536 | PHARMASERVE INAH TAB 100MG | 單一成分 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 有效 |
| HK-06452 | ISONIAZID TAB 100MG | 單一成分 | ATLANTIC PHARMACEUTICAL LIMITED | 有效 |
| HK-27590 | RIFINAH 150 TAB | 複方 | SANOFI HONG KONG LIMITED | 有效 |
| HK-27593 | RIFINAH 300 TAB | 複方 | SANOFI HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

上表未列的另有 HK-26892（RIFATER TAB，複方）。

<!-- review:begin hk-lic-20261201s-isoniazid-1 -->

> **查核更正（2026-12-01）**：原文為「另有 HK-26892（RIFATER TAB）一張，合計 6 張有效許可證。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-isoniazid-1 -->

---

<!-- review:begin hk-lf-20261225-isoniazid-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Isoniazid 在資料中有 6 項註冊，其中 6 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | isoniazid | 3 |
| 有效成分組合（註冊名單原文） | isoniazid; rifampicin | 2 |
| 有效成分組合（註冊名單原文） | isoniazid; pyrazinamide; rifampicin | 1 |
| 註冊證持有商 | SANOFI HONG KONG LIMITED | 3 |
| 註冊證持有商 | DRUG PROCUREMENT & CLINIC SERVICE DIVISION OF THE DRUG OFFICE, DEPARTMENT OF HEALTH | 1 |
| 註冊證持有商 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 1 |
| 註冊證持有商 | ATLANTIC PHARMACEUTICAL LIMITED | 1 |
| 製劑類別 | 單一成分 | 3 |
| 製劑類別 | 複方 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-isoniazid-1 -->

## 安全性考量

- **禁忌症（知識圖譜資料，非仿單內容）**：肝衰竭、急性肝衰竭、肝病、肝炎、遺傳性紫質症／紫質症、膽囊疾病、糖尿病、糖尿病酮酸中毒、痛風、周邊神經疾病／周邊神經病變、物質濫用／依賴、慢乙醯化者。
- **藥物交互作用**：共查得 100 筆，以下為部分範例：
  - 中度：Acarbose、Albiglutide、Alogliptin、Metformin、Pioglitazone、Metronidazole、Budesonide、Canagliflozin、Dapagliflozin、Chlorpropamide、Calcitriol、Cholecalciferol
  - 輕度：Hydrocortisone、Triamcinolone、Dexamethasone、Betamethasone

  交互作用以降血糖藥物與類固醇為主，合併使用時需留意血糖變化。

詳細警語請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗，文獻多為個案報告，且關聯僅限於結核相關的眼部疾病，無法推論到一般結膜炎。
- 高 TxGNN 分數屬於計算預測，證據等級僅 L4。

**若要推進需要：**
- 將目標縮小為結核相關的泡疹性角結膜炎或眼結核，而非廣義結膜炎。
- 取得香港仿單的警語與禁忌，並補齊作用機轉資料。
- 評估給藥途徑（全身 vs. 局部）及肝毒性、周邊神經病變等風險。
- 蒐集前瞻性或較高品質的研究證據，再重新評估。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: isoniazid prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6dab7b7b-a3a9-47ef-b423-134bc6970d8b) |
| 2026-12-01 | 「另有 HK-26892，合計 6 張有效」→「上表未列的另有 HK-26892」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

