---
layout: default
title: Amantadine
parent: 僅模型預測 (L5)
nav_order: 46
drugbank_id: DB00915
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Amantadine：預測新適應症為Rasmussen 亞急性腦炎 (Rasmussen subacute encephalitis)（證據等級 L5）。原適應症：帕金森氏症及相關動作障礙"
monitor_inn: "Amantadine"
predicted_indications: ["Rasmussen subacute encephalitis", "transaldolase deficiency", "myelitis", "PLA2G6-associated neurodegeneration"]
---

# Amantadine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Amantadine：從帕金森氏症到 Rasmussen 亞急性腦炎
{: .text-alpha }

## 一句話總結

Amantadine（金剛烷胺）原本用於帕金森氏症及相關錐體外徑疾病的治療。
TxGNN 模型預測它可能對 **Rasmussen 亞急性腦炎 (Rasmussen subacute encephalitis)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個預測，僅屬模型推論階段。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 帕金森氏症及相關動作障礙（香港許可證未載明核准適應症文字） |
| 預測新適應症 | Rasmussen 亞急性腦炎 (Rasmussen subacute encephalitis) |
| TxGNN 預測分數 | 0.9948 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Amantadine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Amantadine用於治療帕金森氏症患者的運動困難，或作為levodopa/carbidopa的輔助治療用於出現「關閉期」（'off' episodes）的帕金森氏症患者時，其發揮療效的機轉尚不清楚。Amantadine為NMDA受體的弱效非競爭性拮抗劑。」英文原文："The mechanism by which amantadine exerts efficacy in the treatment of dyskinesia in patients with Parkinson's disease or as adjunctive treatment to levodopa/carbidopa in patients with Parkinson's disease experiencing 'off' episodes is unknown. Amantadine is a weak uncompetitive antagonist of the NMDA receptor."（[DailyMed: Gocovri (amantadine) prescribing information, Adamas Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82ff865f-78f3-4c94-b6a9-727a54944b28)，版本日期 2026-10-05；查閱日期 2026-11-19）。根據已知藥理知識，amantadine 是 NMDA 受體拮抗劑，也具有多巴胺調節作用。Rasmussen 腦炎是一種免疫介導的慢性腦炎，與麩胺酸相關的興奮性神經毒性損傷可能有關，因此在機轉上存在一個可能但**尚未驗證**的連結。

原適應症（帕金森氏症等動作障礙）與 Rasmussen 腦炎同屬中樞神經系統疾病，但病理本質不同：前者以神經退化為主，後者以免疫發炎為主。此推論屬推測性質，缺乏所提供資料的支持。

**其他預測的參考：**
- **脊髓炎 (myelitis)**（分數 0.9924，L4）：文獻多半與小兒麻痺後症候群的疲勞處理有關，屬間接證據，並非針對脊髓炎本身的治療。
- **PLA2G6 相關神經退化 (PLA2G6-associated neurodegeneration)**（分數 0.9923，L4）：僅有 1 篇針對另一亞型（PKAN）步態障礙的文獻，屬類比性間接證據。
- **轉醛醇酶缺乏症 (transaldolase deficiency)**（分數 0.9927，L5）：屬戊糖磷酸途徑代謝疾病，與 amantadine 藥理無明顯關聯，此分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。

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
| HK-27366 | PK-MERZ TAB 100MG | 單一成分 | HONGKONG WINHEALTH PHARMA GROUP CO. LIMITED | 有效 |
| HK-34789 | ENZIL TAB 100MG | 單一成分 | YUNG SHIN CO LTD | 有效 |
| HK-62120 | AMANDIN CAPSULES 100MG | 單一成分 | YAT SENG TRADING CO | 有效 |
| HK-45493 | PMS-AMANTADINE HYDROCHLORIDE CAP 100MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-59608 | AMANTADINE F.C. TAB 100MG | 單一成分 | JULIUS CHEN & COMPANY (HK) LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-amantadine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Amantadine 在資料中有 5 項註冊，其中 5 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | amantadine hydrochloride | 4 |
| 有效成分組合（註冊名單原文） | amantadine sulfate | 1 |
| 註冊證持有商 | HONGKONG WINHEALTH PHARMA GROUP CO. LIMITED | 1 |
| 註冊證持有商 | YUNG SHIN CO LTD | 1 |
| 註冊證持有商 | YAT SENG TRADING CO | 1 |
| 註冊證持有商 | TRENTON-BOMA LTD | 1 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 1 |
| 製劑類別 | 單一成分 | 5 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 5 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-amantadine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自知識圖譜關聯，非仿單內容）：多系統萎縮、姿勢性姿態心搏過速症候群、姿態性低血壓、癲癇、腎臟病、膿輸尿管、充血性心衰竭、精神病性疾患、類精神分裂症、精神疾患、情感性精神分裂症、黑色素瘤、隅角閉鎖型青光眼、物質相關疾患／濫用依賴、異位性濕疹、皮膚炎。
- **藥物交互作用**：共查得 93 筆，以下為主要項目：
  - **重度**：Bupropion
  - **中度**：抗膽鹼藥物類，如 Atropine、Scopolamine、Hyoscyamine、Dicyclomine、Glycopyrronium、Clidinium、Mepenzolate、Methscopolamine、Propantheline、Trospium；另有 Metoclopramide、Polyethylene glycol（含電解質）、Picosulfuric acid、Sodium sulfate

仿單警語與禁忌資料尚未取得，詳細資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- Rasmussen 腦炎的預測分數雖高（0.9948），但沒有任何臨床試驗或文獻，證據等級僅為 L5，機轉連結也屬推測。
- 作用機轉與仿單安全性資料皆有缺口，目前無法進入安全性篩選。

**若要推進需要：**
- 取得 DrugBank 的作用機轉（MOA）資料
- 取得香港衛生署仿單的警語與禁忌資料
- 針對 Rasmussen 腦炎進行系統性文獻與試驗檢索，並評估 NMDA 拮抗作用的實驗依據
- 若考慮其他預測，可優先探討**脊髓炎**與 **PLA2G6 相關神經退化**（均為 L4），但需先釐清現有文獻實際對應的疾病（如小兒麻痺後症候群、PKAN）與預測適應症的差異

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Gocovri (amantadine) prescribing information, Adamas Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82ff865f-78f3-4c94-b6a9-727a54944b28) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 5 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

