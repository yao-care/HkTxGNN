---
layout: default
title: Methylene Blue
parent: 僅模型預測 (L5)
nav_order: 574
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "METHYLENE BLUE"
predicted_indications: ["bronchitis"]
description: "Methylene Blue：預測新適應症為支氣管炎 (bronchitis)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Methylene Blue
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

## Methylene Blue: 支氣管炎 (bronchitis)
{: .text-alpha }

## 一句話總結

Methylene Blue（亞甲藍）原本用於治療高鐵血紅素血症（methemoglobinemia）與硫血紅素血症（sulfhemoglobinemia）。
TxGNN 模型預測它可能對**支氣管炎 (Bronchitis)** 有效，但目前**沒有任何臨床試驗**，檢索到的文獻也**沒有直接支持治療用途的證據**，屬於僅有模型預測的階段。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 支氣管炎 (bronchitis) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Methylene Blue 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Methylene blue 是一種水溶性噻嗪染料，可促進 metHb 經非酵素性氧化還原反應轉化為血紅素。在體內，methylene blue 首先經由 NADPH 還原酶轉化為 leucomethylene blue（LMB）。隨後由 LMB 分子將 metHb 的三價鐵還原為正常血紅素的二價鐵狀態。」英文原文："Methylene blue is a water soluble thiazine dye that promotes a non-enyzmatic redox conversion of metHb to hemoglobin. In situ, methylene blue is first converted to leucomethylene blue (LMB) via NADPH reductase. It is the LMB molecule which then reduces the ferric iron of metHb to the ferrous state of normal hemoglobin."（[DailyMed: Provayblue (methylene blue) prescribing information, American Regent, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4f6848e5-35ed-4046-b13c-3032b5ba3232)，版本日期 2025-05-28；查閱日期 2026-11-19）。根據已知的藥理學背景，亞甲藍可抑制一氧化氮合成酶（NOS）與鳥苷酸環化酶，並具有氧化還原循環特性，理論上可能影響呼吸道發炎或氧化壓力。

然而，檢索到的文獻**並未驗證**這個假設。這些文獻多半是將亞甲藍當作染色劑的診斷研究（如支氣管鏡染色），或是與亞甲藍無關的研究（植物精油、生物感測器、β 受體阻斷劑、心內膜炎個案）。這個關聯較可能是關鍵字檢索造成的假象，而非治療證據。

**其他預測適應症的補充說明：**

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

以下為「支氣管炎」預測項下的文獻，皆為臨床前、診斷或與亞甲藍治療無關的研究：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [9387672](https://pubmed.ncbi.nlm.nih.gov/9387672/) | 1996 | 診斷研究 | Zhonghua Wai Ke Za Zhi | 支氣管鏡亞甲藍染色：97.14% 中央型惡性支氣管腫瘤著色，支氣管炎僅 8.33% 著色（診斷用途，非治療） |
| [7313968](https://pubmed.ncbi.nlm.nih.gov/7313968/) | 1981 | 診斷研究 | Terapevticheskii Arkhiv | 以亞甲藍進行色素內視鏡，鑑別消化道與支氣管腫瘤的良惡性 |
| [8420409](https://pubmed.ncbi.nlm.nih.gov/8420409/) | 1993 | 方法學 | Am Rev Respir Dis | 比較五種標記物（含亞甲藍）以定量支氣管肺泡灌洗的肺泡液量 |
| [6121761](https://pubmed.ncbi.nlm.nih.gov/6121761/) | 1982 | 臨床前藥理 | Int J Clin Pharmacol Ther Toxicol | β 阻斷劑研究；亞甲藍僅用於測定循環時間 |
| [31419501](https://pubmed.ncbi.nlm.nih.gov/31419501/) | 2020 | 臨床前 | J Ethnopharmacol | Lippia alnifolia 精油對天竺鼠氣管的舒張作用（與亞甲藍無關） |
| [21767626](https://pubmed.ncbi.nlm.nih.gov/21767626/) | 2011 | 臨床前 | J Ethnopharmacol | Aloysia gratissima 抗憂鬱樣作用（與亞甲藍無關） |
| [29254574](https://pubmed.ncbi.nlm.nih.gov/29254574/) | 2018 | 分析方法 | Anal Chim Acta | 茶鹼電化學適體感測器（與亞甲藍無關） |
| [20084922](https://pubmed.ncbi.nlm.nih.gov/20084922/) | 2009 | 個案報告 | Mikrobiyol Bul | 免疫功能正常患者的卡他莫拉菌心內膜炎（與亞甲藍無關） |

---

<!-- review:begin hk-lt-20261225-methylene_blue-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Methylene Blue 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT07835932](https://clinicaltrials.gov/study/NCT07835932) | Randomised Controlled Trial of Fluorescent Urography Using Intravenous Methylene Blue Compared to White Light Alone in Left-sided Colorectal Surgery | Phase 4 | Not Yet Recruiting | 108 | Prince of Wales Hospital, The Chinese University of Hong Kong | 2026-10-01 – 2029-10-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-methylene_blue-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-59020 | METHYLENE BLUE INJ 10MG/ML | 單一成分 | SINO-ASIA PHARMACEUTICAL SUPPLIES LTD | 有效 |

<!-- licenses:end -->

製造商：SINO-ASIA PHARMACEUTICAL SUPPLIES LTD。

---

<!-- review:begin hk-lf-20261225-methylene_blue-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Methylene Blue 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | methylene blue | 1 |
| 註冊證持有商 | SINO-ASIA PHARMACEUTICAL SUPPLIES LTD | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-methylene_blue-1 -->

## 安全性考量

- **知識圖譜標示的禁忌相關疾病**（來自 TxGNN 知識圖譜，非仿單文字，僅供參考）：
  - 心血管：高血壓、充血性心衰竭、冠狀動脈疾病、心臟猝停、心臟傳導疾病
  - 肝腎：肝衰竭、肝病、肝硬化、腎臟疾病、膿尿輸尿管
  - 血液：G6PD 缺乏症、貧血、巨球性貧血、凝血疾病、血友病
  - 代謝：糖尿病、糖尿病酮酸中毒、肝醣儲積症、胱胺酸尿症、半乳糖血症、高血鈣、腎鈣質沉著症、磷代謝疾病
  - 其他：胃炎、膽囊疾病、良性攝護腺增生、重症肌無力、神經肌肉接合部疾病
- **藥物交互作用**：已查得 100 筆交互作用，以下為部分主要項目：
  - **嚴重 (Major)**：Isometheptene、Bupropion、Morphine、Diethylpropion、Ephedrine、Fenfluramine、Mazindol、Ondansetron、Opium、Phentermine、Lorcaserin、Dolasetron、Dexfenfluramine、Granisetron、Palonosetron
  - **中度 (Moderate)**：Epinephrine（含眼用、外用劑型）、Ephedrine（鼻用）
  - 其中多數為血清素類或擬交感神經類藥物，實際風險請參考完整交互作用資料與仿單。

香港仿單的警語與禁忌資料尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 支氣管炎的預測分數雖高（0.9997），但沒有臨床試驗，文獻也沒有治療證據，僅屬 L5 的模型預測，且關聯可能是檢索假象。
- 另外兩項預測落在高鐵血紅素血症範圍，與原適應症重疊，不構成新的再利用機會。

**若要推進需要：**
- 取得亞甲藍在呼吸道發炎或氧化壓力方面的機轉資料與前臨床研究（如 NOS/鳥苷酸環化酶途徑）
- 補齊 DrugBank 的作用機轉資料
- 取得香港仿單，確認核准適應症、警語與禁忌
- 若評估先天性高鐵血紅素血症（還原酶缺乏型），需釐清其是否屬於現有核准適應症的延伸
- 針對高 DDI 風險（特別是血清素症候群風險）與 G6PD 缺乏症等族群，建立安全性監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Provayblue (methylene blue) prescribing information, American Regent, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4f6848e5-35ed-4046-b13c-3032b5ba3232) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

