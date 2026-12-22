---
layout: default
title: Arginine Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 81
evidence_level: L5
indication_count: 1
drugbank_id: DB00125
monitor_inn: "Arginine"
predicted_indications: ["gastroparesis (disease)"]
last_modified_at: 2026-12-22
description: "Arginine Hydrochloride：預測新適應症為胃輕癱 (gastroparesis (disease))（證據等級 L5）。香港藥劑製品註冊：36 張（有效 36 張）"
---

# Arginine Hydrochloride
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

## Arginine Hydrochloride: 胃輕癱 (gastroparesis (disease))
{: .text-alpha }

## 一句話總結

Arginine Hydrochloride 是 L-精胺酸的鹽酸鹽，為一氧化氮合成酶（NOS）的受質，在香港以複方胺基酸輸液等製劑形式上市。
TxGNN 模型預測它可能對**胃輕癱 (gastroparesis (disease))** 有效。
目前**沒有相關臨床試驗**，僅有 **9 篇文獻**，且皆為前臨床或間接研究。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 胃輕癱 (gastroparesis (disease)) |
| TxGNN 預測分數 | 0.9942 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 36 張／共 36 張） |
| 許可證數 | 36 張（有效 36 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Arginine Hydrochloride 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「靜脈輸注 R-Gene ® 10 常會使腦下垂體功能正常之受試者的血漿人類生長激素 (HGH) 濃度顯著上升。此功能受損的病人，這種上升通常會減弱或不出現。」英文原文："Intravenous infusion of R-Gene ® 10 often induces a pronounced rise in the plasma level of human growth hormone (HGH) in subjects with intact pituitary function. This rise is usually diminished or absent in patients with impairment of this function."（[DailyMed: R-Gene (arginine hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6accf33f-9841-4327-8923-93c42020ef12)，版本日期 2024-04-02；查閱日期 2026-12-22）。不過，已知 L-精胺酸是一氧化氮合成酶（NOS）的受質，而一氧化氮介導的抑制性神經傳導，對胃部容受性、幽門放鬆與胃竇蠕動都很重要。

在糖尿病及其他類型的胃輕癱中，已有文獻描述 nNOS 表現神經元減少與氮能（nitrergic）放鬆功能受損（PMID 18312542、35380456）。最直接的機轉線索來自小鼠研究（PMID 25057793）：糖皮質素誘發的胃輕癱與 L-精胺酸耗竭有關，補充精胺酸可逆轉胃排空延遲，顯示 NO 合成的受質供應可能是限制因素。

但這些都是動物實驗。人類糖尿病性胃輕癱的主要缺陷常是 nNOS 神經元或卡哈氏間質細胞（ICC）的流失，而非受質不足，因此補充精胺酸未必能矯正根本病變。0.9942 的 TxGNN 分數是計算預測，不是臨床證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下表依與主題的相關程度排列，均為前臨床或間接研究，無 RCT。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [25057793](https://pubmed.ncbi.nlm.nih.gov/25057793/) | 2014 | 動物實驗（小鼠） | Endocrinology | 糖皮質素經由耗竭 L-精胺酸誘發胃輕癱，是最直接相關的證據 |
| [35380456](https://pubmed.ncbi.nlm.nih.gov/35380456/) | 2022 | 動物實驗（大鼠） | Am J Physiol Gastrointest Liver Physiol | 帕金森氏症大鼠模型幽門括約肌氮能放鬆受損，伴隨胃排空延遲 |
| [18312542](https://pubmed.ncbi.nlm.nih.gov/18312542/) | 2008 | 動物實驗（大鼠） | Neurogastroenterol Motil | 糖尿病 BB 大鼠空腸肌間神經病變，與 nNOS 表現變化有關 |
| [19023028](https://pubmed.ncbi.nlm.nih.gov/19023028/) | 2009 | 動物實驗（犬） | Am J Physiol Gastrointest Liver Physiol | 同步胃電刺激經氮能路徑改善迷走神經切除造成的胃容受性受損（器械介入，間接） |
| [31984783](https://pubmed.ncbi.nlm.nih.gov/31984783/) | 2020 | 動物實驗（大鼠） | Am J Physiol Gastrointest Liver Physiol | 薦神經刺激可增加大鼠胃容受性（器械介入，間接） |
| [21193530](https://pubmed.ncbi.nlm.nih.gov/21193530/) | 2011 | 機轉研究 | Am J Physiol Gastrointest Liver Physiol | 高血糖經結狀神經節 KATP 通道抑制胃動力，非精胺酸特異 |
| [18322959](https://pubmed.ncbi.nlm.nih.gov/18322959/) | 2008 | 動物實驗（小鼠） | World J Gastroenterol | 研究 ghrelin 與 GHRP-6 對糖尿病胃輕癱小鼠的胃動力作用，非精胺酸特異 |
| [8194696](https://pubmed.ncbi.nlm.nih.gov/8194696/) | 1994 | 動物實驗（大鼠） | Gastroenterology | 食物蛋白過敏反應造成胃排空延遲，相關性較低 |
| [33867519](https://pubmed.ncbi.nlm.nih.gov/33867519/) | 2021 | 病例報告 | Am J Case Rep | m.3243A>G 帶因者生活型態改變後乳酸正常化，僅與粒線體疾病中的精胺酸有關，相關性低 |

## 香港上市資訊

香港共有 36 張許可證，目前皆為有效狀態，均為含 Arginine Hydrochloride 的複方製劑（如胺基酸輸液、全靜脈營養乳劑等），沒有單一成分製劑。複方許可證不能用來說明單一成分藥物的核准情形，因此此處僅列出部分代表性複方品項：

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-06059 | PAN-AMIN G INJ | 複方 | LUEN CHEONG HONG LTD | 有效 |
| HK-32746 | AMINOPLASMAL HEPA-10% INJ | 複方 | B. BRAUN MEDICAL (HK) LTD | 有效 |
| HK-36470 | VAMINOLACT I.V. SOLUTION | 複方 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-46283 | AMINOLEBAN INJ | 複方 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 有效 |
| HK-50080 | NUTRIFLEX LIPID PERI EMULSION FOR INF. | 複方 | B. BRAUN MEDICAL (HK) LTD | 有效 |

上表列出其中 5 張（共 36 張）。

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有任何直接研究精胺酸用於胃輕癱的臨床試驗或人體文獻，證據僅止於動物實驗與機轉推論，因此證據等級為 L5，僅屬模型預測。
- 小鼠研究雖顯示精胺酸耗竭與胃輕癱有關，但人類胃輕癱的主要病變可能是神經元或 ICC 流失，補充受質未必有效。

**若要推進需要：**
- 取得 DrugBank 作用機轉資料，並補齊香港仿單的警語與禁忌資料
- 在糖尿病性或特發性胃輕癱的動物模型中，驗證精胺酸補充能否改善胃排空
- 評估人體病理（nNOS 神經元、ICC 是否保留），釐清哪些患者可能受益
- 若前臨床結果正向，再設計小型探索性人體試驗（如胃排空閃爍造影為終點），並確認給藥途徑與劑量

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: R-Gene (arginine hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6accf33f-9841-4327-8923-93c42020ef12) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: R-Gene (arginine hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6accf33f-9841-4327-8923-93c42020ef12) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

