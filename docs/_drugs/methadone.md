---
layout: default
title: Methadone
parent: 中證據等級 (L3-L4)
nav_order: 569
drugbank_id: DB00333
evidence_level: L4
indication_count: 7
last_modified_at: 2026-11-24
description: "Methadone：預測新適應症為妥瑞氏症 (Tourette syndrome)（證據等級 L4）。原適應症：資料未載明"
monitor_inn: "Methadone"
predicted_indications: ["Tourette syndrome", "nephrogenic syndrome of inappropriate antidiuresis", "trichotillomania", "headache disorder", "manic bipolar affective disorder", "trigeminal autonomic cephalalgia", "common cold"]
---

# Methadone
{: .fs-9 }

證據等級: **L4** | 預測適應症: **7** 個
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

## Methadone：從 opioid 依賴治療到妥瑞氏症
{: .text-alpha }

## 一句話總結

Methadone 是 mu 類鴉片受體促效劑，在香港已上市（具體核准適應症未在本次資料中載明）。
TxGNN 模型預測它可能對**妥瑞氏症 (Tourette syndrome)** 有效，
但目前**沒有臨床試驗**，僅有 **4 篇相關文獻**（其中只有 1 篇 1992 年的小型臨床報告直接討論此用途），證據仍屬早期。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未載明（香港許可證未列出核准適應症文字） |
| 預測新適應症 | 妥瑞氏症 (Tourette syndrome) |
| TxGNN 預測分數 | 0.9976 |
| 證據等級 | L4 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold（列為研究問題，暫不推進） |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Methadone 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Methadone hydrochloride 是一種 mu 受體致效劑；為一種合成類鴉片，具有多種在性質上與 morphine 相似的作用，其中最主要者涉及中樞神經系統及由平滑肌構成的器官。Methadone 戒斷症候群雖然在性質上與 morphine 相似，但不同之處在於其發作較慢、病程較長，且症狀較輕。」英文原文："Methadone hydrochloride is a mu-agonist; a synthetic opioid with multiple actions qualitatively similar to those of morphine, the most prominent of which involves the central nervous system and organs composed of smooth muscle. The methadone withdrawal syndrome, although qualitatively similar to that of morphine, differs in that the onset is slower, the course is more prolonged, and the symptoms are less severe."（[DailyMed: Methadose Dispersible (methadone hydrochloride) prescribing information, SpecGx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=544483e6-6f9d-4371-9e93-313e54e0ea05)，版本日期 2026-08-04；查閱日期 2026-11-19）。根據已知藥理，methadone 是 mu 類鴉片受體促效劑，同時具有 NMDA 受體拮抗作用。鴉片系統會調節多巴胺與紋狀體迴路，而這些迴路與抽動症狀的產生有關，因此機轉上有一定合理性。

相關文獻也提供間接支持：一篇 1992 年的報告（PMID 1728167）以 methadone 治療妥瑞氏症，另一篇 2007 年文章（PMID 17102981）指出鴉片類藥物對難治型強迫症與妥瑞氏症可能有效，並與 5-HT2A/C 受體機轉相關。妥瑞氏症與強迫症屬於相近的臨床譜系。

需要注意：目前證據僅限於小型或個案層級的資料，0.9976 的 TxGNN 分數只是模型預測，不等於臨床證明。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [1728167](https://pubmed.ncbi.nlm.nih.gov/1728167/) | 1992 | 個案報告／小型臨床研究 | Am J Psychiatry | 以 methadone 治療妥瑞氏症，是唯一直接的臨床訊號（無摘要可供細讀） |
| [17102981](https://pubmed.ncbi.nlm.nih.gov/17102981/) | 2007 | 前臨床／回顧 | Psychopharmacology | 鴉片類藥物對難治型強迫症與妥瑞氏症有效；探討 5-HT2A/C 受體機轉 |
| [15247538](https://pubmed.ncbi.nlm.nih.gov/15247538/) | 2004 | 回顧 | Curr Opin Neurol | 非遺傳性舞蹈症的成因回顧，與 methadone 的直接關聯有限 |
| [39086469](https://pubmed.ncbi.nlm.nih.gov/39086469/) | 2024 | 回顧 | Palliat Care Soc Pract | 晚期癌症神經病變性疼痛的新型藥物，與妥瑞氏症關聯有限 |

<!-- review:begin hk-lt-20261225-methadone-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Methadone 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT05913284](https://clinicaltrials.gov/study/NCT05913284) | Intravenous Methadone in Perioperative Acute and Chronic Management in Chinese Adult Cardiac Surgical Patients | Phase 3 | Completed | 86 | Prince of Wales Hospital | 2023-01-15 – 2024-12-10 |
| [NCT06728371](https://clinicaltrials.gov/study/NCT06728371) | Intravenous Methadone for Sternotomy Pain Control in Cardiac Surgery | Phase 3 | Completed | 86 | Prince of Wales Hospital | 2024-03-01 – 2024-12-10 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-methadone-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-01207 | METHADONE TAB BP 5 MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-65009 | METHADONE LINCTUS 80MG/20ML (NEW FORMULA) | 單一成分 | DRUG PROCUREMENT & CLINIC SERVICE DIVISION OF THE DRUG OFFICE, DEPARTM… | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-methadone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Methadone 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | methadone hydrochloride | 2 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 1 |
| 註冊證持有商 | DRUG PROCUREMENT & CLINIC SERVICE DIVISION OF THE DRUG OFFICE, DEPARTMENT OF HEALTH | 1 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-methadone-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自 TxGNN 知識圖譜的藥物－疾病禁忌關聯，並非仿單內容）：
  - 心臟相關：長 QT 症候群（含家族性）、尖端扭轉型心動過速、心臟傳導疾病、心因性猝死
  - 呼吸／神經：呼吸衰竭、氣喘、癲癇、顱內高壓、假性腦瘤
  - 消化道：麻痺性腸阻塞、腸阻塞、發炎性腸道疾病、困難梭狀芽孢桿菌結腸炎、膽囊疾病
  - 其他：肝病、腎病、甲狀腺功能低下、良性攝護腺增生、低血壓、物質濫用／依賴、尿道狹窄
- **藥物交互作用**：共查得 100 筆，以下為部分重大（Major）交互作用：
  - Morphine
  - Bupropion
  - Clarithromycin
  - Dexamethasone
  - Alvimopan
  - Cisapride
  - Picosulfuric acid
  - Polyethylene glycol（含電解質）

  中度交互作用包括 famotidine、cimetidine、aprepitant、atropine、loperamide 等。
- 另外，文獻提到 methadone 可能引起心搏過緩，且有 QTc 延長與濫用風險。

仿單的警語與禁忌資料未能取得，詳細資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**（維持研究問題狀態）

**理由：**
- 妥瑞氏症只有 1992 年的小型報告與機轉性文獻支持，無任何臨床試驗，證據等級為 L4。
- Methadone 的 QTc 延長、藥物交互作用多、濫用潛力等安全風險明顯，而妥瑞氏症已有風險較低的現行治療選項。

**若要推進需要：**
- 取得完整的作用機轉資料與香港仿單的警語、禁忌資料
- 詳讀 1992 年報告全文，評估病例數與療效、安全性結果
- 設計小規模探索性研究，並納入 QTc 與心電圖監測計畫
- 評估與現行妥瑞氏症標準治療相比的風險效益
- 確認原適應症與核准劑型，以釐清可行的給藥途徑

## 其他預測適應症（附註）

其餘預測適應症證據更弱，均不建議優先考慮：

| 預測適應症 | TxGNN 分數 | 證據等級 | 說明 |
|-----------|-----------|---------|------|
| 腎因性抗利尿激素不當分泌症候群 | 0.9973 | L5 | 無臨床試驗與文獻；病因為 V2 受體功能增強，缺乏機轉依據 |
| 拔毛症 | 0.9967 | L5 | 無證據；有效的是鴉片拮抗劑，而 methadone 為促效劑，作用方向可能相反 |
| 頭痛疾患 | 0.9935 | L5 | 文獻多為鴉片使用障礙與圍手術期內容，疑為關鍵字重疊；鴉片類易造成藥物過度使用型頭痛 |
| 躁型雙極性情感疾患 | 0.9932 | L4 | 僅有 1982 年小型研究（PMID 6959168）顯示 methadone 減輕躁症患者的欣快與誇大症狀，其餘多為共病流行病學資料 |
| 三叉自律神經頭痛 | 0.9905 | L4 | 唯一文獻顯示 methadone 可能誘發或加重叢集性頭痛，屬不良訊號 |
| 普通感冒 | 0.9902 | L5 | 文獻為冷壓痛覺測試，與感冒無關，屬偽陽性比對 |

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Methadose Dispersible (methadone hydrochloride) prescribing information, SpecGx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=544483e6-6f9d-4371-9e93-313e54e0ea05) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

