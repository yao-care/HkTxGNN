---
layout: default
title: Ertapenem
parent: 僅模型預測 (L5)
nav_order: 336
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "ERTAPENEM"
predicted_indications: ["bacterial arthritis"]
description: "Ertapenem：預測新適應症為細菌性關節炎 (bacterial arthritis)（證據等級 L5）。香港藥劑製品註冊：4 張（有效 4 張）"
---

# Ertapenem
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

## Ertapenem: 細菌性關節炎 (bacterial arthritis)
{: .text-alpha }

## 一句話總結

Ertapenem 是廣譜碳青黴烯類（carbapenem）抗生素，原本用於細菌性肺炎、鏈球菌肺炎及消化鏈球菌（Peptostreptococcus）感染。
TxGNN 模型預測它可能對**細菌性關節炎 (Bacterial Arthritis)** 有效，但目前**無登記的臨床試驗**，僅有 **10 篇文獻**（多為病例報告與小型觀察性研究）支持，屬於早期的模型預測方向。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 細菌性關節炎 (bacterial arthritis) |
| TxGNN 預測分數 | 0.9972 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

註：資料中的原適應症來源為資料庫記載，香港許可證的核准適應症文字並無記載。

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ertapenem 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Ertapenem sodium 為一種 carbapenem 類抗生素。[…] Ertapenem 在體外對革蘭氏陽性及革蘭氏陰性需氧菌與厭氧菌具有活性。Ertapenem 的殺菌活性源自於抑制細胞壁合成，並經由 ertapenem 與青黴素結合蛋白（PBPs）結合而介導。」英文原文："Ertapenem sodium is a carbapenem antibiotic. […] Ertapenem has in vitro activity against Gram-positive and Gram-negative aerobic and anaerobic bacteria. The bactericidal activity of ertapenem results from the inhibition of cell wall synthesis and is mediated through ertapenem binding to penicillin binding proteins (PBPs)."（[DailyMed: Invanz (ertapenem sodium) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33f3b99b-fa82-42e0-26bf-f49891ae3d22)，版本日期 2026-02-04；查閱日期 2026-11-19）。不過 Ertapenem 屬於碳青黴烯類，其類別機轉已相當明確：結合細菌的青黴素結合蛋白（PBP），抑制細胞壁合成，進而殺菌。

它對多數腸內桿菌科細菌、鏈球菌與厭氧菌都有活性，而這些正是細菌性關節炎與骨關節感染常見的致病菌。原適應症（肺炎、厭氧菌感染）與新適應症同屬細菌感染，因此在機轉上有合理的延伸性。

須注意：TxGNN 的高分（0.9972）是計算預測，不等於臨床證據。目前支持的資料以個案報告和小型觀察性研究為主。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [24709258](https://pubmed.ncbi.nlm.nih.gov/24709258/) | 2014 | 世代研究 | Antimicrob Agents Chemother | 306 位門診長期使用 Ertapenem 的回溯性研究，適應症包含骨關節感染，探討長期療效與安全性 |
| [31220276](https://pubmed.ncbi.nlm.nih.gov/31220276/) | 2019 | 世代研究 | J Antimicrob Chemother | 10 位骨關節感染患者以皮下 β-內醯胺類做長期抑制性治療 |
| [39193962](https://pubmed.ncbi.nlm.nih.gov/39193962/) | 2024 | 世代研究 | Clin Lab | 分析 4 歲以下兒童骨關節感染的致病菌分布與抗藥性 |
| [41878879](https://pubmed.ncbi.nlm.nih.gov/41878879/) | 2026 | 世代研究 | J Antimicrob Chemother | 探討 Temocillin 作為第三代頭孢菌素抗藥腸內桿菌骨關節感染的替代選擇（碳青黴烯為現行常用治療） |
| [22233826](https://pubmed.ncbi.nlm.nih.gov/22233826/) | 2011 | 個案報告 | J Chemother | 肺炎克雷伯菌引起的腕關節敗血性關節炎，以 Ertapenem 加 Levofloxacin 成功治療 |
| [31352398](https://pubmed.ncbi.nlm.nih.gov/31352398/) | 2019 | 個案報告 | BMJ Case Rep | 糖尿病足 Citrobacter koseri 骨髓炎合併敗血性關節炎，以 Ertapenem 成功治療 |
| [31585203](https://pubmed.ncbi.nlm.nih.gov/31585203/) | 2020 | 個案報告與回顧 | Anaerobe | 副腐敗梭菌引起的肩關節敗血性關節炎與骨髓炎 |
| [37578166](https://pubmed.ncbi.nlm.nih.gov/37578166/) | 2023 | 個案報告與回顧 | J Investig Med High Impact Case Rep | 免疫功能正常成人的 Prevotella bivia 敗血性關節炎 |
| [38924836](https://pubmed.ncbi.nlm.nih.gov/38924836/) | 2024 | 體外研究 | Diagn Microbiol Infect Dis | Auranofin 可恢復 Ertapenem 對碳青黴烯抗藥大腸桿菌的敏感性 |
| [29183082](https://pubmed.ncbi.nlm.nih.gov/29183082/) | 2017 | 回顧 | JAMA | 化膿性汗腺炎的診斷與治療進展（與本適應症關聯較低） |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-51101 | INVANZ FOR INJ 1G | 單一成分 | MERCK SHARP & DOHME (ASIA) LTD | 有效 |
| HK-64357 | CSPC-ETA ERTAPENEM POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION OR INJECTION… | 單一成分 | JINDUN PHARMA (H.K.) LIMITED | 有效 |
| HK-68079 | ERTAPENEM KABI POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 1G | 單一成分 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-68815 | ERTEMILL POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION/INJECTION 1G | 單一成分 | CHEMILL PHARMA LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-ertapenem-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ertapenem 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ertapenem (as sodium) | 4 |
| 註冊證持有商 | MERCK SHARP & DOHME (ASIA) LTD | 1 |
| 註冊證持有商 | JINDUN PHARMA (H.K.) LIMITED | 1 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 1 |
| 註冊證持有商 | CHEMILL PHARMA LIMITED | 1 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ertapenem-1 -->

## 安全性考量

- **知識圖譜標示的禁忌/需留意疾病**：癲癇、腎臟疾病、輸尿管積膿、困難梭狀芽孢桿菌結腸炎、新生兒壞死性腸炎（此為模型知識圖譜資料，非仿單原文）。
- **藥物交互作用**：共查得 38 筆。其中 **Major** 等級為 Bupropion（可能增加癲癇風險，需特別留意）；**Moderate** 等級為 Picosulfuric acid、聚乙二醇（含電解質的 3350）、硫酸鈉；其餘多為等級未明。

其他警語與仿單禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 目前僅有個案報告、小型世代研究與體外資料，無任何登記的臨床試驗，證據等級為 L4；TxGNN 高分僅屬計算預測。
- 作用機轉資料與香港仿單的警語及適應症資料尚有缺口，無法進入安全性篩選。

**若要推進需要：**
- 取得香港衛生署仿單，補齊警語、禁忌與核准適應症
- 補充 DrugBank 的作用機轉資料
- 針對細菌性關節炎或骨關節感染，系統性收集 Ertapenem 的比較性研究，或設計前瞻性研究
- 評估癲癇風險與 Bupropion 等藥物交互作用的處置方式
- Ertapenem 合併 Cefazolin 用於 MSSA 菌血症已有 Phase 2（NCT04886284，招募中）與 Phase 4（NCT07148960）試驗，證據進展較快，可作為後續評估重點。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Invanz (ertapenem sodium) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33f3b99b-fa82-42e0-26bf-f49891ae3d22) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

