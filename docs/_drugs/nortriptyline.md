---
layout: default
title: Nortriptyline
parent: 中證據等級 (L3-L4)
nav_order: 631
evidence_level: L3
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "NORTRIPTYLINE"
predicted_indications: ["attention deficit-hyperactivity disorder", "attention deficit hyperactivity disorder, inattentive type"]
description: "Nortriptyline：預測新適應症為注意力不足過動症 (attention deficit-hyperactivity disorder)（證據等級 L3）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Nortriptyline
{: .fs-9 }

證據等級: **L3** | 預測適應症: **2** 個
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

## Nortriptyline: 注意力不足過動症 (attention deficit-hyperactivity disorder)
{: .text-alpha }

## 一句話總結

Nortriptyline 是一種三環抗憂鬱藥，原本用於焦慮症、精神官能症與輕鬱症（情感低落症）。
TxGNN 模型預測它可能對**注意力不足過動症 (Attention Deficit-Hyperactivity Disorder)** 有效，
目前雖無已登記的臨床試驗，但有 **15 篇相關文獻**（其中含 1 篇 Cochrane 系統性回顧與 1 篇 RCT）支持這個方向。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 注意力不足過動症 (attention deficit-hyperactivity disorder) |
| TxGNN 預測分數 | 0.9942 |
| 證據等級 | L3（有 RCT 與系統性回顧，但無已完成的 Phase 3 試驗登記，故採保守判定） |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Nortriptyline 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「三環類抗憂鬱劑提升情緒的機轉目前尚不明確。Pamelor 不是單胺氧化酶抑制劑。它可抑制多種不同物質的活性，例如組織胺、5-羥色胺及乙醯膽鹼。」英文原文："The mechanism of mood elevation by tricyclic antidepressants is at present unknown. Pamelor is not a monoamine oxidase inhibitor. It inhibits the activity of such diverse agents as histamine, 5-hydroxytryptamine, and acetylcholine."（[DailyMed: Pamelor (nortriptyline hydrochloride) prescribing information, SpecGx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e17dc299-f52d-414d-ab6e-e809bd6f8acb)，版本日期 2024-12-04；查閱日期 2026-11-19）。根據藥物類別的已知藥理，Nortriptyline 是三環抗憂鬱藥，主要抑制正腎上腺素再回收，對血清素再回收的抑制較弱。

核准的非興奮劑類 ADHD 藥物（如 atomoxetine）同樣是透過增強前額葉皮質的正腎上腺素傳導來發揮作用。因此 Nortriptyline 用於 ADHD 在藥理上有合理基礎。一項 PET 研究也顯示，Nortriptyline 在憂鬱症患者身上會佔據正腎上腺素轉運體 (NET)，與此機轉相符。

文獻也指出，三環抗憂鬱藥（尤其是偏正腎上腺素作用的 desipramine 與 nortriptyline）是 ADHD 的替代治療選項，但因治療指數窄與心血管毒性疑慮，使用受到限制。以上機轉連結是依藥物類別的已知藥理推論，並非來自本報告所整理的 MOA 資料。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [25238582](https://pubmed.ncbi.nlm.nih.gov/25238582/) | 2014 | 系統性回顧 (Cochrane) | Cochrane Database Syst Rev | 評估三環抗憂鬱藥作為兒童與青少年 ADHD 二線治療的效果 |
| [11052409](https://pubmed.ncbi.nlm.nih.gov/11052409/) | 2000 | RCT | J Child Adolesc Psychopharmacol | 對照試驗，評估 Nortriptyline 用於兒童與青少年 ADHD 的療效與耐受性 |
| [22700161](https://pubmed.ncbi.nlm.nih.gov/22700161/) | 2012 | 隨機雙盲對照試驗 | Pediatr Nephrol | 探討 Nortriptyline 對 ADHD 兒童遺尿症的療效、耐受性與副作用 |
| [8428873](https://pubmed.ncbi.nlm.nih.gov/8428873/) | 1993 | 臨床研究 | J Am Acad Child Adolesc Psychiatry | 以 Nortriptyline 治療合併抽動症或妥瑞氏症的 ADHD 兒童 |
| [8444763](https://pubmed.ncbi.nlm.nih.gov/8444763/) | 1993 | 病歷回顧（58 例） | J Am Acad Child Adolesc Psychiatry | 回顧 Nortriptyline 用於兒童與青少年 ADHD 的潛在效益 |
| [8444754](https://pubmed.ncbi.nlm.nih.gov/8444754/) | 1993 | 回溯性研究 | J Am Acad Child Adolesc Psychiatry | 評估兒童與青少年使用 Nortriptyline 的血中濃度與心電圖影響 |
| [15064003](https://pubmed.ncbi.nlm.nih.gov/15064003/) | 2004 | Review | Psychiatr Clin North Am | 非興奮劑治療成人 ADHD 的文獻支持，三環抗憂鬱藥為替代選項，但心血管毒性限制使用 |
| [12270803](https://pubmed.ncbi.nlm.nih.gov/12270803/) | 2002 | Review | Adolesc Med | 青少年 ADHD 藥物治療回顧，將 Nortriptyline 列為有效藥物之一 |
| [22303520](https://pubmed.ncbi.nlm.nih.gov/22303520/) | 2012 | 治療建議 | Ann Clin Psychiatry | CANMAT 對情緒障礙合併 ADHD 患者的處置建議 |
| [24345533](https://pubmed.ncbi.nlm.nih.gov/24345533/) | 2014 | PET 機轉研究 | Int J Neuropsychopharmacol | Nortriptyline 在憂鬱症患者中佔據正腎上腺素轉運體 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-19691 | NORTRILEN TAB 25MG | 單一成分 | Lundbeck HK Limited | 有效 |
| HK-19687 | NORTRILEN TAB 10MG | 單一成分 | Lundbeck HK Limited | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單一成分製劑，由 Lundbeck HK Limited 持有。

<!-- review:begin hk-lic-20261201s-nortriptyline-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證皆為單一成分製劑，由 Lundbeck HK Limited 持有，目前均為有效狀態。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-nortriptyline-1 -->

<!-- review:begin hk-lf-20261225-nortriptyline-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Nortriptyline 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | nortriptyline (as hydrochloride) | 2 |
| 註冊證持有商 | Lundbeck HK Limited | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-nortriptyline-1 -->

## 安全性考量

- **知識圖譜標示的潛在禁忌疾病**（來自藥物與疾病關聯資料，並非仿單文字）：
  - 心臟相關：long QT 症候群（含家族性）、尖端扭轉型心律不整、心傳導疾病、心肌梗塞、冠狀動脈血栓、心臟驟停
  - 腦血管相關：中風、腦血管疾病、腦梗塞
  - 其他：肝衰竭、腎衰竭／尿毒症、癲癇、躁型雙極性疾患、開角型青光眼／青光眼、良性前列腺增生、物質濫用／依賴、甲狀腺功能亢進（含 Graves 病）、血紅素病變
- **藥物交互作用**：共記錄 100 項，以下為部分示例：
  - 嚴重 (Major)：Epinephrine、Bupropion、Lorcaserin、Potassium citrate、Dolasetron
  - 中度 (Moderate)：Famotidine、Cimetidine、Clarithromycin、Morphine、Atropine、Hyoscyamine、Loperamide 等
- **其他需留意事項**：抗膽鹼作用、心臟傳導影響（需監測 QTc／心電圖）、過量毒性，以及 CYP2D6 相關交互作用。

仿單層級的警語與禁忌資料尚未取得，正式的安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 有 RCT 與 Cochrane 系統性回顧支持，機轉上與已核准的非興奮劑 ADHD 藥物相似，且 TxGNN 預測分數高 (0.9942)。
- 但缺少臨床試驗登記、仿單安全性資料與正式的 MOA 資料，且心臟安全性與交互作用風險明顯，因此只適合附帶防護措施地推進。建議限用於對一線興奮劑與非興奮劑無反應或無法耐受的患者。

**若要推進需要：**
- 取得香港衛生署仿單的警語與禁忌資料，完成安全性篩選
- 補充 Nortriptyline 的作用機轉資料（MOA）
- 詳讀 Cochrane 回顧與 RCT（PMID 11052409）的療效與安全性結論
- 建立心電圖／QTc 監測與 CYP2D6 交互作用管理計畫
- 確認合適的族群（兒童、青少年或成人）、劑量與給藥途徑

**附註：** 第二個預測適應症「注意力不足過動症，注意力不足型」(TxGNN 0.9933) 目前無任何臨床試驗或文獻，僅屬 ADHD 的亞型，其高分可能來自與上位疾病的本體論關聯，建議決策為 Hold，應併入 ADHD 的整體評估。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Pamelor (nortriptyline hydrochloride) prescribing information, SpecGx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e17dc299-f52d-414d-ab6e-e809bd6f8acb) |
| 2026-12-01 | 「兩張…目前均有效」→「上表所列皆為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

