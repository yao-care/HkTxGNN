---
layout: default
title: Daptomycin
parent: 僅模型預測 (L5)
nav_order: 245
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Daptomycin：預測新適應症為退化性關節炎 (Osteoarthritis)（證據等級 L5）。原適應症：香港許可證資料中未載明核准適應症"
monitor_inn: "DAPTOMYCIN"
predicted_indications: ["osteoarthritis", "rheumatoid arthritis", "gout", "pseudoachondroplasia", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachyolmia-amelogenesis imperfecta syndrome"]
---

# Daptomycin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Daptomycin：從細菌感染到退化性關節炎（預測）
{: .text-alpha }

## 一句話總結

Daptomycin 是一種環狀脂肽類抗生素，在香港已上市，用於治療革蘭氏陽性菌感染。
TxGNN 模型預測它可能對**退化性關節炎 (Osteoarthritis)** 有效，但目前**沒有臨床試驗**，文獻多半談的是骨關節*感染*，並非退化性關節炎本身，實際支持度很低。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料中未載明核准適應症 |
| 預測新適應症 | 退化性關節炎 (Osteoarthritis) |
| TxGNN 預測分數 | 0.9986 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Daptomycin 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Daptomycin為一種抗菌藥物。[…] Daptomycin會與細菌細胞膜結合，並引起膜電位迅速去極化。此膜電位的喪失會導致DNA、RNA及蛋白質合成受抑制，進而導致細菌細胞死亡。」英文原文："Daptomycin is an antibacterial drug. […] Daptomycin binds to bacterial cell membranes and causes a rapid depolarization of membrane potential. This loss of membrane potential causes inhibition of DNA, RNA, and protein synthesis, which results in bacterial cell death."（[DailyMed: Dapzura Rt (daptomycin) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb1283e1-35b8-425c-b338-d9ac0c7161f8)，版本日期 2022-01-25；查閱日期 2026-11-19）。根據已知資訊，Daptomycin 是環狀脂肽類抗生素，對多數革蘭氏陽性病原菌有抗菌作用，已知可用於皮膚感染、菌血症與右側心內膜炎。

這個預測的合理性其實很有限。檢索到的文獻討論的是 Daptomycin 治療**骨關節感染與人工關節感染**（如葡萄球菌所致），而不是退化性關節炎。這個分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。沒有任何已知機轉能把 Daptomycin 的抗菌作用與軟骨退化連結起來。

其他排名較前的預測中，**類風濕性關節炎**有一篇 2025 年動物實驗（PMID 39571268），指出 Daptomycin 可透過抑制發炎細胞激素與 NF-κB 路徑減輕膠原誘發的關節炎。這屬於前臨床證據，且尚無人體試驗。慢性使用還面臨靜脈給藥與肌肉毒性（CPK 升高）等實務障礙。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

以下為退化性關節炎預測項下的文獻（多為骨關節感染，與退化性關節炎的相關性低）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [23519823](https://pubmed.ncbi.nlm.nih.gov/23519823/) | 2013 | Cohort | International Orthopaedics | 高劑量 Daptomycin 合併 Rifampicin 治療革蘭氏陽性骨關節感染的安全性與療效 |
| [17999973](https://pubmed.ncbi.nlm.nih.gov/17999973/) | 2008 | Cohort | J Antimicrob Chemother | Daptomycin 與標準療法用於金黃色葡萄球菌菌血症相關骨關節感染的療效比較 |
| [22511636](https://pubmed.ncbi.nlm.nih.gov/22511636/) | 2012 | Cohort | J Antimicrob Chemother | Daptomycin 治療髖、膝人工關節感染的臨床經驗 |
| [26235888](https://pubmed.ncbi.nlm.nih.gov/26235888/) | 2015 | Cohort | Int J Antimicrob Agents | 高劑量 Daptomycin（>6 mg/kg）用於複雜骨關節與植入物相關感染 |
| [21477701](https://pubmed.ncbi.nlm.nih.gov/21477701/) | 2010 | Cohort | Medicina Clinica | 西班牙 EU-CORE 資料庫中 Daptomycin 的臨床使用經驗 |
| [25650692](https://pubmed.ncbi.nlm.nih.gov/25650692/) | 2015 | Cohort | Surgical Infections | 骨關節感染葡萄球菌的微生物特性十年變化 |
| [22854340](https://pubmed.ncbi.nlm.nih.gov/22854340/) | 2012 | In vitro | J Antibiotics | 人工關節感染葡萄球菌的體外藥物感受性 |
| [23312602](https://pubmed.ncbi.nlm.nih.gov/23312602/) | 2013 | Survey | Int J Antimicrob Agents | 美國感染症醫師處理人工關節感染的實務調查 |
| [32206362](https://pubmed.ncbi.nlm.nih.gov/32206362/) | 2020 | Case report | Case Rep Orthop | 一名退化性關節炎病人經診斷為慢性紋狀棒狀桿菌化膿性關節炎 |
| [41853106](https://pubmed.ncbi.nlm.nih.gov/41853106/) | 2026 | Case report | ASM Case Reports | 原生關節 Corynebacterium propinquum 化膿性關節炎首例報告 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-57551 | CUBICIN FOR INJ 500MG | 單一成分 | MERCK SHARP & DOHME (ASIA) LTD | 有效 |
| HK-67114 | DAPTOMYCIN POWDER FOR SOLUTION FOR INJECTION/INFUSION 500MG | 單一成分 | I & C (HONG KONG) LIMITED | 有效 |
| HK-67646 | DAPTOMYCIN POWDER FOR SOLUTION FOR INJECTION/INFUSION 500MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-68014 | DAPTOMYCIN POWDER FOR SOLUTION FOR INJECTION/INFUSION 500MG | 單一成分 | CHEMILL PHARMA LIMITED | 有效 |

上表列出其中 4 張（共 6 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-daptomycin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Daptomycin 在資料中有 6 項註冊，其中 6 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | daptomycin | 6 |
| 註冊證持有商 | MERCK SHARP & DOHME (ASIA) LTD | 1 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 1 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 1 |
| 註冊證持有商 | CHEMILL PHARMA LIMITED | 1 |
| 註冊證持有商 | UNITED ITALIAN CORP (HK) LTD | 1 |
| 註冊證持有商 | 其餘 1 項 | 1 |
| 製劑類別 | 單一成分 | 6 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-daptomycin-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自知識圖譜的藥物－疾病關聯，非仿單原文）：肌病變、肌肉疾病、骨骼肌疾病、家族性週期性麻痺、腹瀉性疾病、困難梭狀芽孢桿菌結腸炎、嬰兒壞死性小腸結腸炎、嗜伊紅性肺炎、肺嗜伊紅球增多症、周邊神經病變、周邊神經系統疾病。
- **藥物交互作用**（共 12 筆，多為中度）：
  - 中度：Rosuvastatin、Simvastatin、Ibuprofen、Diclofenac、Celecoxib、Cyclosporine、Mycophenolic acid、Ethinylestradiol、Picosulfuric acid、Iobenguane (I-131)
  - 輕度：Warfarin、Dicoumarol
- **與預測適應症相關的安全疑慮**：已有病例報告顯示 Daptomycin 可引起橫紋肌溶解，並因高尿酸血症誘發急性痛風性關節炎（PMID 36693494）。

仿單的警語與禁忌資料尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 退化性關節炎預測缺乏臨床試驗，且文獻討論的是骨關節感染，並非退化性關節炎的療效，高分來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。
- 此外存在肌肉毒性與需靜脈給藥等實務障礙，目前不建議推進。

**若要推進需要：**
- 取得香港仿單的警語、禁忌與核准適應症資料。
- 補齊作用機轉資料。
- 若要探索，較值得優先研究的是**類風濕性關節炎**（已有動物模型的抗發炎證據），需先做更多前臨床驗證與肌肉安全性評估，再考慮人體研究。
- 其餘排名較後的預測（如痛風、罕見骨骼發育不良）缺乏證據或有安全疑慮，不建議投入資源。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Dapzura Rt (daptomycin) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb1283e1-35b8-425c-b338-d9ac0c7161f8) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

