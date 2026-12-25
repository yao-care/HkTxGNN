---
layout: default
title: Tropicamide
parent: 僅模型預測 (L5)
nav_order: 913
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Tropicamide：預測新適應症為馬尾症候群 (Cauda Equina Syndrome)（證據等級 L5）。原適應症：睫狀肌麻痺 (Cycloplegia)"
monitor_inn: "TROPICAMIDE"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome"]
---

# Tropicamide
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

## Tropicamide：從睫狀肌麻痺到馬尾症候群
{: .text-alpha }

## 一句話總結

Tropicamide 是一種外用抗毒蕈鹼（抗膽鹼）眼藥水，原本用於睫狀肌麻痺（cycloplegia）與散瞳檢查。
TxGNN 模型預測它可能對**馬尾症候群 (Cauda Equina Syndrome)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅為模型預測訊號。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 睫狀肌麻痺 (Cycloplegia) |
| 預測新適應症 | 馬尾症候群 (Cauda Equina Syndrome) |
| TxGNN 預測分數 | 0.9953 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Tropicamide 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「此抗膽鹼製劑可阻斷虹膜括約肌及睫狀肌對膽鹼性刺激的反應，使瞳孔擴大（散瞳）。較高濃度製劑（1%）亦會麻痺調節功能。」英文原文："This anticholinergic preparation blocks the responses of the sphincter muscle of the iris and the ciliary muscle to cholinergic stimulation, dilating the pupil (mydriasis). The stronger preparation (1%) also paralyzes accommodation."（[DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d)，版本日期 2023-02-15；查閱日期 2026-11-19）。根據已知資訊，Tropicamide 是外用抗膽鹼藥物，屬短效散瞳劑，用於檢查水晶體、玻璃體與視網膜。藥理資料顯示它可作用於 M2、M3、M4、M5 毒蕈鹼受體。

TxGNN 的預測分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。

但這個關聯並不穩固：Tropicamide 為眼用製劑，全身暴露極低，難以對膀胱或腸道症狀發揮作用，也無法處理馬尾症候群的根本問題（神經根受壓，屬於需緊急手術的狀況）。

其他排名較前的預測也屬同類：神經性膀胱（該疾病名稱在本體論中已標示為過時，分數 0.9913）與大腸激躁症（分數 0.9912）。這兩者雖有抗膽鹼藥物的類別層級理由，但都已有成熟藥物，且同樣沒有任何臨床或文獻證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記

---

## 文獻證據

目前無相關文獻

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-16911 | MYDRIACYL OPHTH SOLN 1% | 單一成分 | ALCON HONG KONG LTD | 有效 |
| HK-35610 | MYDRIN-P OPHTH SOLUTION | 複方 | SANTEN PHARMACEUTICAL (HONG KONG) LIMITED | 有效 |
| HK-66512 | MYDREPHRINE-P OPHTHALMIC SOLUTION | 複方 | MAIN LIFE CORP LTD | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-tropicamide-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Tropicamide 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | phenylephrine hydrochloride; tropicamide | 2 |
| 有效成分組合（註冊名單原文） | tropicamide | 1 |
| 註冊證持有商 | ALCON HONG KONG LTD | 1 |
| 註冊證持有商 | SANTEN PHARMACEUTICAL (HONG KONG) LIMITED | 1 |
| 註冊證持有商 | MAIN LIFE CORP LTD | 1 |
| 製劑類別 | 複方 | 2 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-tropicamide-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自知識圖譜關聯，非仿單內容）：高血壓、開角型青光眼、閉角型青光眼、高眼壓、糖尿病、糖尿病酮酸中毒、心因性猝死、心臟傳導疾病、甲狀腺功能亢進、格雷夫斯病、甲狀腺毒症、心肌缺血、冠狀動脈疾病。
- **藥物交互作用**：共查得 14 筆，其中 10 筆來自 DDInter，嚴重程度均為未知，涉及 Atropine、Brimonidine、Warfarin、Simvastatin、Prednisolone、Famotidine、Lidocaine、Fluconazole、Vancomycin、Potassium chloride。其餘 4 筆為毒蕈鹼受體（M2–M5）的藥理作用標靶資料，並非藥物交互作用。
- 若轉為全身用藥，預期會出現口乾、便秘、尿滯留等抗膽鹼副作用。

香港仿單的警語與禁忌資料尚未取得，詳細內容請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 三個預測適應症（馬尾症候群、神經性膀胱、大腸激躁症）都只有模型分數，沒有臨床試驗、文獻或前臨床證據（L5）。
- Tropicamide 僅有眼用製劑，全身暴露極低，且現有抗膽鹼藥物已能涵蓋相關需求，再利用的附加價值低。

**若要推進需要：**
- 補齊作用機轉資料（MOA），特別是受體選擇性
- 取得香港仿單的警語與禁忌，完成安全性篩選
- 評估是否有可行的全身或膀胱內給藥劑型及劑量
- 進行文獻與試驗的系統性檢索，確認是否有任何前臨床支持
- 與現有抗膽鹼藥物比較，說明再利用的臨床價值

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

