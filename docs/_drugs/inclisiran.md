---
layout: default
title: Inclisiran
parent: 僅模型預測 (L5)
nav_order: 466
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Inclisiran：預測新適應症為鉀缺乏症 (Potassium Deficiency Disease)（證據等級 L5）。原適應症：目前缺乏香港許可證的適應症文字資料"
monitor_inn: "Inclisiran"
predicted_indications: ["potassium deficiency disease", "esophageal disease", "atypical coarctation of aorta", "migraine disorder", "non-syndromic esophageal malformation", "migraine with brainstem aura", "aortic malformation", "esophageal ulcer", "Raynaud disease"]
---

# Inclisiran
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

## Inclisiran：從 PCSK9 相關高膽固醇血症治療到「鉀缺乏症」的模型預測
{: .text-alpha }

## 一句話總結

Inclisiran 是一種靶向 PCSK9 mRNA 的 siRNA 藥物，在香港以 LEQVIO 預填充注射劑上市。
TxGNN 模型預測它可能對**鉀缺乏症 (Potassium Deficiency Disease)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持，屬於純模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 目前缺乏香港許可證的適應症文字資料 |
| 預測新適應症 | 鉀缺乏症 (Potassium Deficiency Disease) |
| TxGNN 預測分數 | 0.9993 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Inclisiran 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Inclisiran 是一種雙股小干擾核糖核酸（siRNA），其正義股上接合三觸角 N-乙醯半乳糖胺（GalNAc），以促進肝細胞攝取。在肝細胞中，inclisiran 利用 RNA 干擾機制，引導 PCSK9 mRNA 的催化性分解。」英文原文："Inclisiran is a double-stranded small interfering ribonucleic acid (siRNA), conjugated on the sense strand with triantennary N-Acetylgalactosamine (GalNAc) to facilitate uptake by hepatocytes. In hepatocytes, inclisiran utilizes the RNA interference mechanism and directs catalytic breakdown of mRNA for PCSK9."（[DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44)，版本日期 2026-08-19；查閱日期 2026-11-19）。根據已知資訊，Inclisiran 是一種 siRNA，作用於肝細胞中的 PCSK9 mRNA，以降低 LDL-C。

然而，PCSK9 靜默與鉀的體內恆定沒有已知關聯。這個高分預測看起來是模型的假象（artifact），沒有任何臨床或文獻資料支持。因此，本報告**不認為此預測在機轉上合理**，僅將其視為需要進一步驗證的計算假說。

其他排名靠前的預測（食道疾病、非典型主動脈縮窄、偏頭痛、雷諾氏病等）同樣缺乏機轉依據與實證資料。

## 臨床試驗證據

目前無與「鉀缺乏症」相關的臨床試驗登記。

補充說明：在排名第 8 的預測（主動脈畸形）下，雖然關聯了兩項 Inclisiran 的 Phase 3 試驗，但它們實際上是兒童家族性高膽固醇血症研究，與主動脈畸形並無直接關係，也與本報告的主要預測無關：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT06597019](https://clinicaltrials.gov/study/NCT06597019) | Phase 3 | 招募中 | 60 | 評估 Inclisiran 用於 6 至未滿 12 歲異合子家族性高膽固醇血症（HeFH）兒童的安全性與療效 |
| [NCT06597006](https://clinicaltrials.gov/study/NCT06597006) | Phase 3 | 招募中 | 9 | 評估 Inclisiran 用於 2 至未滿 12 歲同合子家族性高膽固醇血症（HoFH）兒童的安全性與療效 |

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-inclisiran-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Inclisiran 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT05739383](https://clinicaltrials.gov/study/NCT05739383) | A Study of Inclisiran to Prevent Cardiovascular Events in High-risk Primary Prevention Patients. | Phase 3 | Active Not Recruiting | 14012 | Novartis Investigative Site | 2023-03-09 – 2029-04-16 |
| [NCT07102628](https://clinicaltrials.gov/study/NCT07102628) | Evaluation of Efficacy and Safety of Early in Hospital Initiation of Inclisiran Treatment in Patients With Acute Coronary Syndromes | Phase 3 | Active Not Recruiting | 305 | Novartis Investigative Site | 2025-10-03 – 2027-01-16 |
| [NCT06813911](https://clinicaltrials.gov/study/NCT06813911) | Lp(a) Lowering Study of Pelacarsen (TQJ230) With Background Inclisiran in Participants With Elevated Lp(a) and Established ASCVD | Phase 3 | Terminated | 246 | Novartis Investigative Site | 2025-04-30 – 2026-10-25 |
| [NCT03851705](https://clinicaltrials.gov/study/NCT03851705) | A Study of Inclisiran in Participants With Homozygous Familial Hypercholesterolemia (HoFH) | Phase 3 | Completed | 56 | (50852-001) Queen Mary Hospital | 2019-02-06 – 2021-09-09 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-inclisiran-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67211 | LEQVIO SOLUTION FOR INJECTION IN PRE-FILLED SYRINGE 284MG/1.5ML | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |

上表列出其中 1 張（共 3 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-inclisiran-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Inclisiran 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | inclisiran (as sodium) | 3 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-inclisiran-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測缺乏機轉依據，且沒有任何臨床試驗或文獻支持，證據等級僅為 L5。
- 排名前 10 的預測皆為 L5 且建議 Hold，其中唯一關聯到試驗的項目（主動脈畸形），其試驗也與該疾病無關。

**若要推進需要：**
- 補齊 Inclisiran 的作用機轉資料與香港仿單的警語、禁忌症資料
- 取得香港許可證的核准適應症文字，以釐清原適應症
- 若要探討鉀代謝相關性，需先進行基礎機轉或觀察性研究，確認是否有生物學上的合理連結
- 在缺乏上述證據前，不建議投入資源於此再利用方向

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

