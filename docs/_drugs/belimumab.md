---
layout: default
title: Belimumab
parent: 僅模型預測 (L5)
nav_order: 99
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Belimumab：預測新適應症為原發性血小板釋放障礙 (primary release disorder of platelets)（證據等級 L5）。原適應症：全身性紅斑性狼瘡、兒童全身性紅斑性狼瘡"
monitor_inn: "BELIMUMAB"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "fetal and neonatal alloimmune thrombocytopenia", "severe nonproliferative diabetic retinopathy", "autosomal dominant macrothrombocytopenia"]
---

# Belimumab
{: .fs-9 }

證據等級: **L5** | 預測適應症: **6** 個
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

## Belimumab：從全身性紅斑性狼瘡到原發性血小板釋放障礙
{: .text-alpha }

## 一句話總結

Belimumab 是一種抑制 BLyS (BAFF) 的單株抗體，原本用於治療全身性紅斑性狼瘡（含兒童型）。
TxGNN 模型預測它可能對**原發性血小板釋放障礙 (primary release disorder of platelets)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 全身性紅斑性狼瘡、兒童全身性紅斑性狼瘡 |
| 預測新適應症 | 原發性血小板釋放障礙 (primary release disorder of platelets) |
| TxGNN 預測分數 | 0.9996 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Belimumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「BENLYSTA 是一種 BLyS 專一性抑制劑，可阻斷可溶性 BLyS（一種 B 細胞存活因子）與其位於 B 細胞上之受體結合。BENLYSTA 並不直接與 B 細胞結合，而是藉由與 BLyS 結合，抑制 B 細胞（包括自體反應性 B 細胞）的存活，並減少 B 細胞分化為產生免疫球蛋白的漿細胞。」英文原文："BENLYSTA is a BLyS-specific inhibitor that blocks the binding of soluble BLyS, a B-cell survival factor, to its receptors on B cells. BENLYSTA does not bind B cells directly, but by binding BLyS, BENLYSTA inhibits the survival of B cells, including autoreactive B cells, and reduces the differentiation of B cells into immunoglobulin-producing plasma cells."（[DailyMed: Benlysta (belimumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2fa3c528-1777-4628-8a55-a69dae2381a3)，版本日期 2026-10-30；查閱日期 2026-11-19）。根據已知資訊，Belimumab 是一種單株抗體，抑制可溶性 BLyS (BAFF)，進而減少自體反應性 B 細胞的存活，這是它在紅斑性狼瘡中發揮療效的基礎。

然而，原發性血小板釋放障礙通常是遺傳性的血小板功能缺陷（顆粒分泌或訊號傳遞異常），並非由 B 細胞介導。因此，機轉上看不出合理的關聯。0.9996 的高分僅是模型預測，沒有試驗或文獻佐證，**不宜單憑分數推論有效**。

### 其他預測適應症（同樣僅有模型預測，皆無試驗或文獻）

| 排名 | 預測疾病 | TxGNN 分數 | 機轉關聯評估 |
|------|---------|-----------|-------------|
| 2 | 假性類血友病因子缺乏症 (pseudo-von Willebrand disease) | 0.9996 | 為 GP1BA 功能增強突變，與 BAFF 無關 |
| 3 | 血小板無力症 (Glanzmann thrombasthenia) | 0.9988 | 為 αIIbβ3 缺陷；僅輸血後產生同種抗體這一點有間接、推測性的關聯 |
| 4 | 胎兒及新生兒同種免疫性血小板低下症 (FNAIT) | 0.9959 | 母體同種抗體介導，B 細胞/漿細胞生物學上較有理論關聯，但懷孕期安全性資料有限，且 IgG1 抗體可通過胎盤 |
| 5 | 重度非增殖性糖尿病視網膜病變 | 0.9905 | 以微血管病變、VEGF 和發炎為主，無 BAFF 角色 |
| 6 | 體染色體顯性巨血小板減少症 | 0.9904 | 為巨核細胞/血小板生成的遺傳缺陷，非自體免疫 |

其中 FNAIT 在理論上最合理，但仍只是假說，若要研究，需以研究問題的方式審慎處理，並考量胎兒暴露風險。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-belimumab-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Belimumab 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01705977](https://clinicaltrials.gov/study/NCT01705977) | Belimumab Assessment of Safety in SLE | Phase 4 | Completed | 4019 | GSK Investigational Site | 2012-11-27 – 2022-08-10 |
| [NCT00424476](https://clinicaltrials.gov/study/NCT00424476) | A Study of Belimumab in Subjects With Systemic Lupus Erythematosus (SLE) | Phase 3 | Completed | 865 | Pamela Youde Nethersole Eastern Hospital · Rheumatology Assessment and Treatment Center, Pok Oi Hospital · Tuen Mun Hospital | 2007-05 – 2010-03 |
| [NCT00712933](https://clinicaltrials.gov/study/NCT00712933) | A Continuation Trial for Subjects With Lupus That Completed Protocol HGS1006-C1056 or HGS1006-C1057 | Phase 3 | Completed | 738 | GSK Investigational Site | 2008-05-30 – 2016-12-09 |
| [NCT01639339](https://clinicaltrials.gov/study/NCT01639339) | Efficacy and Safety of Belimumab in Patients With Active Lupus Nephritis | Phase 3 | Completed | 448 | GSK Investigational Site | 2012-07-12 – 2020-03-12 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-belimumab-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66372 | BENLYSTA SOLUTION FOR INJECTION IN PRE-FILLED PEN 200MG/ML | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-61385 | BENLYSTA POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 400MG | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-61384 | BENLYSTA POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 120MG | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單一成分製劑，持證商為 GlaxoSmithKline Limited。

<!-- review:begin hk-lic-20261201s-belimumab-1 -->

> **查核更正（2026-12-01）**：原文為「三張許可證皆為單一成分、狀態有效，持證商為 GlaxoSmithKline Limited。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-belimumab-1 -->

<!-- review:begin hk-lf-20261225-belimumab-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Belimumab 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | belimumab | 3 |
| 註冊證持有商 | GLAXOSMITHKLINE LIMITED | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-belimumab-1 -->

## 安全性考量

- **藥物交互作用**：共查得 69 筆交互作用，以下為部分代表：
  - **Major（嚴重）**：Adalimumab、Baricitinib、Certolizumab pegol、卡介苗（BCG，Tice 株活菌）
  - **Moderate（中度）**：Azathioprine、Alemtuzumab、Anakinra、Canakinumab、Roflumilast、破傷風類毒素、炭疽疫苗、霍亂活疫苗等
  - **Minor（輕微）**：各種鋅鹽（醋酸鋅、葡萄糖酸鋅、硫酸鋅、氯化鋅）

  整體而言，與其他免疫抑制劑/生物製劑併用以及活性減毒疫苗，是需要特別留意的重點。

- **懷孕相關**：Belimumab 為 IgG1 抗體，可通過胎盤，且懷孕期安全性資料有限。若考慮用於 FNAIT 等情境，須特別評估胎兒暴露風險。

警語與禁忌症的詳細內容請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 六個預測適應症皆只有模型分數，沒有任何臨床試驗或文獻（證據等級 L5），且多數疾病的病理機轉與 BAFF/B 細胞無關。
- 目前也缺乏作用機轉與仿單安全性資料，無法進入安全性篩選階段。

**若要推進需要：**
- 取得 DrugBank 的作用機轉資料，補足機轉關聯分析
- 下載並解析香港衛生署的仿單，補齊警語、禁忌症與核准適應症
- 若要優先探索，可從 FNAIT 著手，先做系統性文獻回顧與機轉驗證（含胎盤transfer 與懷孕安全性評估）
- 在取得任何前臨床或臨床證據前，不建議投入進一步開發資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Benlysta (belimumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2fa3c528-1777-4628-8a55-a69dae2381a3) |
| 2026-12-01 | 「三張皆單一成分、有效」→「上表所列皆為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

