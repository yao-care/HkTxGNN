---
layout: default
title: Propylthiouracil
parent: 中證據等級 (L3-L4)
nav_order: 742
evidence_level: L4
indication_count: 2
last_modified_at: 2026-11-24
description: "Propylthiouracil：預測新適應症為甲狀腺素受體 β 突變引起的甲狀腺素抗性症候群 (Resistance to thyroid hormone due to a mutat…（證據等級 L4）。原適應症：甲狀腺機能亢進、Graves 病、甲狀腺毒症、甲狀腺危象"
monitor_inn: "PROPYLTHIOURACIL"
predicted_indications: ["resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "hyperthyroxinemia"]
---

# Propylthiouracil
{: .fs-9 }

證據等級: **L4** | 預測適應症: **2** 個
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

## Propylthiouracil：從甲狀腺機能亢進到甲狀腺素受體 β 突變引起的甲狀腺素抗性症候群
{: .text-alpha }

## 一句話總結

Propylthiouracil (PTU，丙硫氧嘧啶) 是抗甲狀腺藥物，原本用於甲狀腺機能亢進、Graves 病、甲狀腺毒症與甲狀腺危象。
TxGNN 模型預測它可能對**甲狀腺素受體 β 突變引起的甲狀腺素抗性症候群**有效，但目前**沒有臨床試驗**，只有 4 篇文獻（皆為小鼠模型或個案報告），且機轉分析顯示此方向有潛在風險。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 甲狀腺機能亢進、Graves 病、甲狀腺毒症、甲狀腺危象 |
| 預測新適應症 | 甲狀腺素受體 β 突變引起的甲狀腺素抗性症候群 (Resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta) |
| TxGNN 預測分數 | 0.9966 |
| 證據等級 | L4 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

其他預測適應症（供參考）：

| 排名 | 預測適應症 | TxGNN 分數 | 證據等級 | 建議 |
|------|-----------|-----------|---------|------|
| 3 | 高甲狀腺素血症 (Hyperthyroxinemia) | 0.9908 | L4 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Propylthiouracil 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「丙硫氧嘧啶（Propylthiouracil）抑制甲狀腺激素的合成，因此可有效治療甲狀腺功能亢進症。本藥不會使已儲存於甲狀腺內或在血液中循環的甲狀腺素及三碘甲狀腺原氨酸失去活性，亦不會干擾口服或注射給予之甲狀腺激素的療效。」英文原文："Propylthiouracil inhibits the synthesis of thyroid hormones and thus is effective in the treatment of hyperthyroidism. The drug does not inactivate existing thyroxine and triiodothyronine that are stored in the thyroid or circulating in the blood, nor does it interfere with the effectiveness of thyroid hormones given by mouth or by injection."（[DailyMed: propylthiouracil prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d819e532-09ac-434a-84a6-636c4204c7aa)，版本日期 2026-08-27；查閱日期 2026-11-19）。根據已知藥理，PTU 抑制甲狀腺過氧化酶 (thyroid peroxidase)，減少甲狀腺素合成，高劑量時也抑制周邊 T4 轉換為 T3。

甲狀腺素抗性症候群 (RTHβ) 的特徵是組織對甲狀腺素反應不良，血中 T4/T3 升高、TSH 卻無法被抑制。理論上，降低甲狀腺素合成可減少 TSH 驅動的甲狀腺刺激。但這同時有明顯風險：已經抗性的組織可能出現甲狀腺機能低下，TSH 進一步上升還會加重甲狀腺腫。因此一般臨床上**避免**對 RTHβ 使用抗甲狀腺藥物。

所以此預測在模型上分數很高，但機轉上並不支持直接使用。檢索到的文獻也沒有任何一篇測試 PTU 作為 RTHβ 的治療。其中一篇個案報告甚至顯示，患者被誤診為甲狀腺毒症而接受 PTU 治療後，甲狀腺腫反而變大。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [12201835](https://pubmed.ncbi.nlm.nih.gov/12201835/) | 2002 | 個案報告／家族研究 | Clin Endocrinol | TRβ 基因 M313T 突變的家族，嬰兒出現新生兒甲狀腺毒症表現，並有母親不孕 |
| [10724359](https://pubmed.ncbi.nlm.nih.gov/10724359/) | 1999 | 個案報告（遺傳） | Endocr J | 泰國女性 TRβ L330S 新生突變；先前被當作甲狀腺毒症以 PTU 治療 9 個月，甲狀腺腫反而變大 |
| [22919057](https://pubmed.ncbi.nlm.nih.gov/22919057/) | 2012 | 前臨床（小鼠） | Endocrinology | TRβ 突變小鼠模型中，TSH 在不對稱甲狀腺癌發展的角色 |
| [21909131](https://pubmed.ncbi.nlm.nih.gov/21909131/) | 2012 | 前臨床（小鼠） | Oncogene | 濾泡性甲狀腺癌小鼠模型中，甲狀腺素活化腫瘤細胞增生 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-47993 | CP-PTU TAB 50MG | 單一成分 | CHRISTO PHARM LTD | 有效 |
| HK-04990 | PROPYLTHIOURACIL TAB 50MG (SYNCO) | 單一成分 | SYNCO (H.K.) LIMITED | 有效 |
| HK-59451 | PYROID TAB 50MG | 單一成分 | NATURAL HEALTH RESOURCES COMPANY LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-propylthiouracil-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Propylthiouracil 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | propylthiouracil | 3 |
| 註冊證持有商 | CHRISTO PHARM LTD | 1 |
| 註冊證持有商 | SYNCO (H.K.) LIMITED | 1 |
| 註冊證持有商 | NATURAL HEALTH RESOURCES COMPANY LIMITED | 1 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-propylthiouracil-1 -->

## 安全性考量

- **主要警語與禁忌症（仿單）**：本報告編製所用資料未包含香港仿單的警語與禁忌症，請參考原廠仿單。
- **知識圖譜標示的禁忌相關疾病**（來自藥物－疾病關聯，非仿單文字）：
  - 血液系統：血小板減少、白血球減少、全血球減少、顆粒球缺乏症、嗜中性白血球減少症（含各類先天性嗜中性白血球減少症）
  - 肝臟：藥物性肝損傷、高膽紅素血症、Gilbert 症候群
  - 內分泌：甲狀腺機能低下、黏液水腫、先天性甲狀腺機能低下
  - 肺部：間質性肺病
- **藥物交互作用**：共查得 83 筆，以下為主要項目：
  - 嚴重 (Major)：Deferiprone（兩者皆可能造成嗜中性白血球減少或顆粒球缺乏）
  - 中度 (Moderate)：Warfarin、Dicoumarol（抗凝血效果可能改變）、Theophylline、Aminophylline、Oxtriphylline、Naltrexone、放射性碘 I-131 與 I-123、Macimorelin

另外，文獻提及 PTU 的肝毒性，且可通過胎盤；用於新生兒或孕婦時需另做安全性評估。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅有模型分數與少量小鼠、個案文獻支持，沒有臨床試驗；機轉上抑制甲狀腺素合成對 RTHβ 可能有害，一般臨床也避免使用抗甲狀腺藥物。
- PTU 另有血液與肝臟相關的安全性疑慮，風險效益不佳。

**若要推進需要：**
- 取得 PTU 的作用機轉與香港仿單的警語、禁忌症資料
- 針對 RTHβ 的機轉與臨床文獻做系統性回顧，確認是否存在任何支持使用的證據
- 若仍要探索，需先有前臨床或小規模臨床研究，並設計肝功能與血球監測

**補充：**新生兒甲狀腺毒症（排名 2）機轉上較合理，可列為後續研究問題。但文獻多為孕期母體治療的指引與回顧，並非直接對新生兒使用 PTU。高甲狀腺素血症（排名 3）是一種實驗室發現，成因不一，不適合給單一建議。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: propylthiouracil prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d819e532-09ac-434a-84a6-636c4204c7aa) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

