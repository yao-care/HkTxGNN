---
layout: default
title: Cyclopentolate
parent: 僅模型預測 (L5)
nav_order: 233
drugbank_id: DB00979
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Cyclopentolate：預測新適應症為馬尾症候群 (Cauda Equina Syndrome)（證據等級 L5）。原適應症：睫狀肌麻痺 (Cycloplegia)"
monitor_inn: "Cyclopentolate"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome"]
---

# Cyclopentolate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Cyclopentolate：從睫狀肌麻痺到馬尾症候群
{: .text-alpha }

## 一句話總結

Cyclopentolate 是一種眼科用的抗蕈毒鹼藥物，原本用於引發睫狀肌麻痺（cycloplegia）。
TxGNN 模型預測它可能對**馬尾症候群 (Cauda Equina Syndrome)** 有效，
但目前**沒有任何臨床試驗或文獻**支持，僅有模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 睫狀肌麻痺 (Cycloplegia) |
| 預測新適應症 | 馬尾症候群 (Cauda Equina Syndrome) |
| TxGNN 預測分數 | 0.9954 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Cyclopentolate 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「此抗膽鹼製劑可阻斷虹膜括約肌及睫狀體調節肌對膽鹼刺激的反應，從而產生瞳孔擴大（散瞳）及調節麻痺（睫狀肌麻痺）。其作用迅速，但作用持續時間較atropine短。」英文原文："This anticholinergic preparation blocks the responses of the sphincter muscle of the iris and the accommodative muscle of the ciliary body to cholinergic stimulation, producing pupillary dilation (mydriasis) and paralysis of accommodation (cycloplegia). It acts rapidly, but has a shorter duration than atropine."（[DailyMed: Cyclogyl (cyclopentolate hydrochloride) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1d008c76-7210-4ace-90fa-7cd22762e12e)，版本日期 2024-06-25；查閱日期 2026-11-19）。根據已知資訊，Cyclopentolate 屬於蕈毒鹼受體拮抗劑（抗膽鹼藥物），這是此藥物類別公認的特性。抗膽鹼藥物可減少逼尿肌過度活動，理論上可能改善馬尾症候群所引起的膀胱功能障礙。

不過，這只是症狀層面的關聯，無法處理底層的神經壓迫病變。馬尾症候群本身屬於需要手術處理的急症，沒有機轉能將 Cyclopentolate 連結到神經減壓或神經修復。

另外，Cyclopentolate 目前是眼用溶液，全身暴露量極低。若要達到有效的全身抗膽鹼濃度，需要不同的劑型與另行的安全性評估。TxGNN 分數雖高，但僅是模型預測。

**其他預測適應症（供參考）：**

| 排名 | 預測適應症 | TxGNN 分數 | 評估 |
|------|-----------|-----------|------|
| 2 | 神經源性膀胱（該疾病術語在本體論中已標示為過時，需對應到現行術語，如神經源性下泌尿道功能障礙） | 0.9940 | 抗蕈毒鹼藥物是神經源性逼尿肌過度活動的既有治療機轉，生物學上合理；但已有更成熟、對膀胱更具選擇性的核准藥物，且眼用劑型不適合全身或膀胱內給藥 |
| 3 | 腸躁症 (Irritable Bowel Syndrome) | 0.9927 | 抗痙攣藥可緩解腹痛與絞痛，類別層級合理；但無直接證據，且全身抗膽鹼作用可能加重便秘型 IBS，眼用劑型也不適合口服給藥 |

三個預測適應症皆無臨床試驗或文獻，證據等級均為 L5。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-25765 | CYCLOGYL OPHTH SOLUTION 1% | 單一成分 | ALCON HONG KONG LTD | 有效 |
| HK-08203 | CYCLOPENTOLATE HCL EYE DROPS 1% (LAB. CHAUVIN) | 單一成分 | BAUSCH & LOMB (HK) LTD | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-cyclopentolate-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Cyclopentolate 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | cyclopentolate hydrochloride | 2 |
| 註冊證持有商 | ALCON HONG KONG LTD | 1 |
| 註冊證持有商 | BAUSCH & LOMB (HK) LTD | 1 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-cyclopentolate-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

以下為根據知識圖譜（非仿單文字）整理的潛在禁忌疾病，僅供參考，需以仿單為準：
- **眼部**：隅角閉鎖型青光眼
- **心血管**：高血壓、心臟病、心血管疾病、冠狀動脈疾病、心因性猝死、心臟傳導疾病、動脈硬化、粥狀動脈硬化
- **代謝／內分泌**：糖尿病、糖尿病酮酸中毒、甲狀腺機能亢進、Graves 病、甲狀腺毒症
- **泌尿**：良性前列腺增生
- **神經**：腦損傷、腦部疾病、唐氏症

藥物交互作用查詢未找到相關資料。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 三個預測適應症皆僅有模型預測（L5），沒有臨床試驗或文獻佐證。
- 現有眼用劑型不適合全身用藥，且各預測適應症已有更成熟的替代藥物。馬尾症候群的核心問題是神經壓迫，抗膽鹼藥物只能處理症狀。

**若要推進需要：**
- 補齊作用機轉（MOA）資料
- 取得香港衛生署仿單的警語與禁忌資料，完成安全性篩選
- 評估是否有適合的全身或膀胱內給藥劑型，並釐清其藥動學與安全性
- 若要優先探索，建議先將「神經源性膀胱」對應到現行本體論術語，再進行文獻與試驗檢索
- 與已核准的選擇性抗蕈毒鹼藥物做比較，確認有無附加價值

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Cyclogyl (cyclopentolate hydrochloride) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1d008c76-7210-4ace-90fa-7cd22762e12e) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

