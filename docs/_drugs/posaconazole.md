---
layout: default
title: Posaconazole
parent: 僅模型預測 (L5)
nav_order: 715
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "POSACONAZOLE"
predicted_indications: ["pneumocystosis"]
description: "Posaconazole：預測新適應症為肺囊蟲病 (pneumocystosis)（證據等級 L5）。香港藥劑製品註冊：4 張（有效 4 張）"
---

# Posaconazole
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

## Posaconazole: 肺囊蟲病 (pneumocystosis)
{: .text-alpha }

## 一句話總結

Posaconazole 是三唑類抗黴菌藥物，原本用於麴菌症、念珠菌症、組織漿菌症等多種黴菌感染。
TxGNN 模型預測它可能對**肺囊蟲病 (Pneumocystosis)** 有效，但目前**沒有直接評估 posaconazole 的臨床試驗**，文獻也僅為間接背景資料，證據屬於模型預測加機轉推論階段。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 肺囊蟲病 (pneumocystosis) |
| TxGNN 預測分數 | 0.9977 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Posaconazole 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Posaconazole是一種azole類抗黴菌藥物。[…] Posaconazole藉由抑制細胞色素P-450依賴性酵素羊毛固醇14α-去甲基酶（負責將真菌細胞膜中的羊毛固醇轉化為麥角固醇），阻斷麥角固醇（真菌細胞膜的關鍵成分）的合成。此作用會導致甲基化固醇前驅物累積及細胞膜內麥角固醇耗竭，從而削弱真菌細胞膜的結構與功能。」英文原文："Posaconazole is an azole antifungal agent. […] Posaconazole blocks the synthesis of ergosterol, a key component of the fungal cell membrane, through the inhibition of cytochrome P-450 dependent enzyme lanosterol 14α-demethylase responsible for the conversion of lanosterol to ergosterol in the fungal cell membrane. This results in an accumulation of methylated sterol precursors and a depletion of ergosterol within the cell membrane thus weakening the structure and function of the fungal cell membrane."（[DailyMed: Noxafil (posaconazole) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b073b082-7b57-4423-8c06-4fd4263d6f84)，版本日期 2026-02-13；查閱日期 2026-11-19）。就一般藥理知識，posaconazole 是三唑類抗黴菌藥，抑制黴菌的羊毛固醇 14-α 去甲基酶（CYP51），阻斷麥角固醇合成，進而破壞黴菌細胞膜。

然而，肺囊蟲（*Pneumocystis jirovecii*）的細胞膜幾乎不含麥角固醇，而是以膽固醇為主。因此，azole 類藥物在此病原體上缺乏明確的作用標的，機轉上的支持其實很薄弱。

TxGNN 模型（深度學習）給出的高分（0.9977）可能反映模型在相關疾病之間學到的相似性，而非經驗證的藥理機制或生物學證據。已知的文獻僅提到 posaconazole 可用於高風險血液腫瘤病人的黴菌預防，並未顯示它對肺囊蟲肺炎本身有效。此預測應視為待驗證的假說。

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT04368559](https://clinicaltrials.gov/study/NCT04368559) | Phase 3 | 已完成 | 602 | 評估 rezafungin（非 posaconazole）預防異體造血幹細胞移植成人侵襲性黴菌感染；與本藥無直接關聯，僅提供抗黴菌預防領域的背景 |

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [26901377](https://pubmed.ncbi.nlm.nih.gov/26901377/) | 2016 | Review | Swiss Med Wkly | 概述念珠菌、麴菌、隱球菌與肺囊蟲感染；提到 posaconazole 等黴菌預防使高風險血液腫瘤病人的侵襲性感染明顯減少 |
| [21973267](https://pubmed.ncbi.nlm.nih.gov/21973267/) | 2011 | Review | Clin Pharmacokinet | 整理抗黴菌藥物在肺上皮襯液的穿透性（藥動學背景） |
| [41232547](https://pubmed.ncbi.nlm.nih.gov/41232547/) | 2026 | Guideline | Lancet Infect Dis | 英國醫學黴菌學會 2025 年嚴重黴菌病診斷建議更新 |
| [41362140](https://pubmed.ncbi.nlm.nih.gov/41362140/) | 2025 | Guideline | Zhonghua Jie He He Hu Xi Za Zhi | 中國侵襲性肺部黴菌病診治指引（2025 版） |
| [35596686](https://pubmed.ncbi.nlm.nih.gov/35596686/) | 2022 | Cohort | Transpl Infect Dis | 肝移植後急性 GVHD 的感染併發症回顧性世代研究 |

以上文獻皆未提供 posaconazole 治療肺囊蟲病的直接證據。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67802 | POSACON ORAL SUSPENSION 40MG/ML | 單一成分 | HIND WING CO LTD | 有效 |
| HK-56439 | NOXAFIL ORAL SUSP 40MG/ML | 單一成分 | MERCK SHARP & DOHME (ASIA) LTD | 有效 |
| HK-68771 | MOMETAMAX ULTRA EAR DROPS SUSPENSION FOR DOGS (VET) | 複方 | MERCK SHARP & DOHME (ASIA) LTD | 有效 |

上表列出其中 3 張（共 4 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-posaconazole-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Posaconazole 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | posaconazole | 3 |
| 有效成分組合（註冊名單原文） | gentamicin (as sulfate); mometasone furoate; posaconazole | 1 |
| 註冊證持有商 | MERCK SHARP & DOHME (ASIA) LTD | 2 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 註冊證持有商 | STADA PHARMACEUTICALS (ASIA) LIMITED | 1 |
| 製劑類別 | 單一成分 | 3 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-posaconazole-1 -->

## 安全性考量

- **藥物交互作用**：已查得 100 筆交互作用，以下列出部分主要項目：
  - **重大（Major）**：Loperamide、Triamcinolone、Budesonide
  - **中度（Moderate）**：Famotidine、Ranitidine、Cimetidine、Omeprazole、Rabeprazole、Hydrocortisone、Dexamethasone、Betamethasone、Aprepitant、Clarithromycin、Saxagliptin、Bisacodyl 等

其他警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有任何直接評估 posaconazole 用於肺囊蟲病的臨床試驗或文獻，唯一的試驗是另一種藥物（rezafungin）。
- 肺囊蟲缺乏麥角固醇，與 azole 類藥物的作用機轉不符，高 TxGNN 分數可能僅反映類別關聯。

**若要推進需要：**
- 取得 posaconazole 的完整作用機轉資料，並驗證其對肺囊蟲的體外或動物模型活性
- 搜尋是否有 posaconazole 用於肺囊蟲病的病例報告或回溯性研究
- 取得香港衛生署核准仿單，補齊警語、禁忌與核准適應症
- 與現行標準治療（如 TMP-SMX）比較，評估潛在臨床定位

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Noxafil (posaconazole) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b073b082-7b57-4423-8c06-4fd4263d6f84) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

