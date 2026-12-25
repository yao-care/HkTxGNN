---
layout: default
title: Flavoxate
parent: 僅模型預測 (L5)
nav_order: 378
drugbank_id: DB01148
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "Flavoxate"
predicted_indications: ["attention deficit hyperactivity disorder, inattentive type", "irritable bowel syndrome", "specific developmental disorder", "attention deficit-hyperactivity disorder", "cauda equina syndrome", "obsolete neurogenic bladder (disease)", "gastroduodenitis", "peptic ulcer disease"]
description: "Flavoxate：預測新適應症為注意力不足過動症（無注意力不足型）(Attention Deficit Hyperactivity Disorder, Inattentive Type)，為模型排名第 1 的預測（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Flavoxate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **8** 個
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

## Flavoxate: 注意力不足過動症（無注意力不足型）(Attention Deficit Hyperactivity Disorder, Inattentive Type)，為模型排名第 1 的預測；另有 7 項預測 (attention deficit hyperactivity disorder, inattentive type)
{: .text-alpha }

## 一句話總結

Flavoxate 是一種泌尿道抗痙攣藥物；香港含本藥成分的許可證皆為單一成分製劑（張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表）。
TxGNN 模型預測它可能對**腸躁症 (Irritable Bowel Syndrome)** 有效（預測分數 0.9974），這是機轉上最合理的預測之一。
不過目前**沒有任何臨床試驗或文獻**支持，僅屬模型預測（證據等級 L5）。

<!-- review:begin hk-lic-20261201s-flavoxate-1 -->

> **查核更正（2026-12-01）**：原文為「Flavoxate 是一種泌尿道抗痙攣藥物，香港目前有 2 張有效的單一成分許可證。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-flavoxate-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 注意力不足過動症（無注意力不足型）(Attention Deficit Hyperactivity Disorder, Inattentive Type)，為模型排名第 1 的預測；另有 7 項預測 (attention deficit hyperactivity disorder, inattentive type) |
| TxGNN 預測分數 | 0.9975 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

**所有預測適應症一覽：**

| 排名 | 預測適應症 | TxGNN 分數 | 證據等級 | 建議 |
|------|-----------|-----------|---------|------|
| 1 | 注意力不足過動症（無注意力不足型） | 0.9975 | L5 | Hold |
| 2 | 腸躁症 (Irritable Bowel Syndrome) | 0.9974 | L5 | Hold |
| 3 | 特定發展障礙 (Specific Developmental Disorder) | 0.9956 | L5 | Hold |
| 4 | 注意力不足過動症 (ADHD) | 0.9939 | L5 | Hold |
| 5 | 馬尾症候群 (Cauda Equina Syndrome) | 0.9927 | L5 | Hold |
| 6 | 神經性膀胱（已過時術語） | 0.9913 | L5 | Hold |
| 7 | 胃十二指腸炎 (Gastroduodenitis) | 0.9912 | L5 | Hold |
| 8 | 消化性潰瘍 (Peptic Ulcer Disease) | 0.9910 | L5 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Flavoxate 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Flavoxate hydrochloride 可對抗泌尿道平滑肌痙攣，並直接作用於肌肉而發揮其效果。在一項針對 11 名正常男性受試者的單一研究中，作用起始時間為 55 分鐘。」英文原文："Flavoxate hydrochloride counteracts smooth muscle spasm of the urinary tract and exerts its effect directly on the muscle. In a single study of 11 normal male subjects, the time to onset of action was 55 minutes."（[DailyMed: flavoxate hydrochloride prescribing information, PuraCap Laboratories LLC dba Blu Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f6a06eda-2480-4c0d-8d1e-9e3e89d3ee88)，版本日期 2025-12-11；查閱日期 2026-11-19）。根據一般藥理認識，Flavoxate 是泌尿道抗痙攣藥，具有平滑肌鬆弛、磷酸二酯酶抑制及微弱抗膽鹼作用，但這些描述並非來自本報告所整理的資料，仍需以正式資料確認。

各預測的合理性差異很大：

- **腸躁症（排名 2）**：平滑肌鬆弛與抗膽鹼作用正是現有腸道抗痙攣藥用於腸躁症的基礎，機轉上有道理，但缺乏 Flavoxate 本身的試驗或文獻，仍未經驗證。
- **神經性膀胱（排名 6）**：Flavoxate 對逼尿肌的抗痙攣作用與膀胱過動、尿急相關，與現有泌尿道用途接近，較像現有適應症的延伸而非真正的再利用。此疾病術語已過時，後續應對應到現行術語（如神經源性逼尿肌過動）。
- **ADHD 相關（排名 1、3、4）**：沒有任何資料支持其機轉。多個高分 ADHD 與神經發展相關預測同時出現，分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。
- **馬尾症候群（排名 5）**：最多只能緩解膀胱痙攣或尿急症狀，無法處理根本的神經壓迫（屬外科急症）。
- **胃十二指腸炎、消化性潰瘍（排名 7、8）**：缺乏對黏膜發炎或胃酸分泌的作用證據；Flavoxate 抗膽鹼作用微弱，標準治療為抑酸與根除幽門螺旋桿菌。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65106 | FUCOTIN TABLETS 200MG | 單一成分 | HITPHARM PHARMACEUTICAL CO LTD | 有效 |
| HK-54672 | FOXATE F.C. TAB 200MG | 單一成分 | SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-flavoxate-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Flavoxate 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | flavoxate hydrochloride | 2 |
| 註冊證持有商 | HITPHARM PHARMACEUTICAL CO LTD | 1 |
| 註冊證持有商 | SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED | 1 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-flavoxate-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自 TxGNN 知識圖譜的藥物－疾病禁忌關聯，非仿單內容）：閉角型青光眼、幽門狹窄、麻痺性腸阻塞、腸阻塞、家族性內臟肌病變、活動性消化性潰瘍、泌尿道阻塞。
  - 值得注意：預測適應症中的「消化性潰瘍」與知識圖譜中的「活動性消化性潰瘍」禁忌互相衝突，這進一步降低該預測的可行性。
- **藥物交互作用**：共查得 74 筆，以下為本次資料中列出的主要項目：
  - **重大 (Major)**：Potassium citrate、Potassium chloride
  - **中度 (Moderate)**：多種抗膽鹼／抗痙攣藥（Hyoscyamine、Atropine、Glycopyrronium、Clidinium、Dicyclomine、Trospium、Mepenzolate、Methscopolamine、Propantheline、Scopolamine），以及 Loperamide、Morphine、Dronabinol、Nabilone、Eluxadoline、Metoclopramide、Pramlintide、Prucalopride
- 仿單的主要警語與禁忌症資料尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 8 項預測皆僅有模型分數支持，沒有臨床試驗與文獻，證據等級均為 L5。
- 香港許可證缺少適應症與仿單安全資料，且存在知識圖譜禁忌關聯（尤其與消化性潰瘍預測衝突），目前不足以推進。

**若要推進需要：**
- 取得香港衛生署仿單，確認原適應症、警語與禁忌症
- 補齊作用機轉（MOA）資料，例如從 DrugBank 取得
- 優先針對**腸躁症**與**神經性膀胱**（改用現行術語）進行系統性文獻與試驗檢索
- 在 ADHD 相關預測投入資源前，先確認這些分數是否只反映 TxGNN 模型（深度學習）從相關疾病學到的相似性，而非生物學證據
- 若進入腸躁症評估，需評估抗膽鹼類藥物重複使用的風險，以及上述禁忌疾病族群的排除標準

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: flavoxate hydrochloride prescribing information, PuraCap Laboratories LLC dba Blu Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f6a06eda-2480-4c0d-8d1e-9e3e89d3ee88) |
| 2026-12-01 | 「目前有 2 張有效單一成分」→「皆為單一成分」＋指向表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

