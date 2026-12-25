---
layout: default
title: Sodium Fluoride
parent: 僅模型預測 (L5)
nav_order: 821
evidence_level: L5
indication_count: 7
monitor_inn: "SODIUM FLUORIDE"
predicted_indications: ["epiglottitis", "urinary tract infection (disease)", "Ureaplasma urethritis", "gonococcal urethritis", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "laryngitis"]
last_modified_at: 2026-11-24
description: "Sodium Fluoride：預測新適應症為會厭炎（證據等級 L5）。原適應症：知識圖譜記錄為維生素缺乏症"
---

# Sodium Fluoride
{: .fs-9 }

證據等級: **L5** | 預測適應症: **7** 個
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

## 氟化鈉（Sodium Fluoride）：從維生素缺乏症到會厭炎
{: .text-alpha }

## 一句話總結

氟化鈉在知識圖譜中記錄的相關用途為維生素缺乏症，在香港則出現在靜脈輸液微量元素製劑的許可證中。
TxGNN 模型預測它可能對**會厭炎 (Epiglottitis)** 有效，但目前**沒有任何臨床試驗與直接相關文獻**，僅有模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜記錄為維生素缺乏症（香港許可證未載明核准適應症文字） |
| 預測新適應症 | 會厭炎 |
| TxGNN 預測分數 | 0.9992 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Sodium Fluoride 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「由Clinpro 5000釋出的氟化物可抑制健康牙齒的去礦化，並促進已去礦化牙齒的再礦化（即修復）。刷牙期間，氟化物會被牙齒及牙菌斑吸收。」英文原文："Fluoride delivered from Clinpro 5000 inhibits the demineralization of sound teeth and enhances the remineralization (i.e., repair) of demineralized teeth. During tooth brushing, fluoride is taken up by teeth and dental plaque."（[DailyMed: Clinpro 5000 (sodium fluoride) prescribing information, Solventum US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a20d3cf0-2e1f-4191-971e-9e47936b4580)，版本日期 2024-08-01；查閱日期 2026-11-19）。氟化鈉的原適應症「維生素缺乏症」僅來自知識圖譜的關聯記錄，並非香港許可證或仿單所載的核准適應症。

會厭炎多由 b 型流感嗜血桿菌或其他細菌引起，標準處置是氣道管理與抗生素。現有資料無法支持氟化鈉在此疾病中有抗菌或其他治療作用，也無法建立機轉上的連結。0.9992 的高分來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，並非生物學證據，不能視為療效證據。

其他排名較前的預測（泌尿道感染、烏雷漿菌尿道炎、淋病性尿道炎、子宮發炎性疾病、黃色肉芽腫性腎盂腎炎、喉炎）同樣沒有臨床試驗或支持性文獻，且多為已有成熟抗生素治療的感染性疾病。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前沒有直接研究氟化鈉治療會厭炎的文獻。

---

<!-- review:begin hk-lt-20261225-sodium_fluoride-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Sodium Fluoride 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04075474](https://clinicaltrials.gov/study/NCT04075474) | Preventing Early Childhood Caries With Silver Diamine Fluoride | N/A | Completed | 730 | Local kindergartens | 2020-10-22 – 2023-10-11 |
| [NCT04163354](https://clinicaltrials.gov/study/NCT04163354) | Glass Ionomer Sealant Versus Fluoride Varnish on Occlusal Caries Prevention | N/A | Unknown | 348 | The University of Hong Kong | 2018-04-11 – 2022-12-31 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-sodium_fluoride-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-39024 | PEDITRACE CONC FOR PARENTERAL INFUSION | 複方 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-65535 | NUTRYELT CONCENTRATE FOR SOLUTION FOR INFUSION | 複方 | BAXTER HEALTHCARE LIMITED | 有效 |
| HK-64379 | ADDAVEN CONCENTRATE FOR SOLUTION FOR INFUSION | 複方 | FRESENIUS KABI HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-sodium_fluoride-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Sodium Fluoride 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | copper chloride; manganese chloride; potassium iodide; sodium fluoride; sodium selenite; zinc chloride | 1 |
| 有效成分組合（註冊名單原文） | chromic chloride; copper gluconate; ferrous gluconate; manganese gluconate; potassium iodide; sodium fluoride; sodium molybdate; sodium selenite; zinc gluconate | 1 |
| 有效成分組合（註冊名單原文） | chromic chloride; copper chloride; ferric chloride; manganese chloride; potassium iodide; sodium fluoride; sodium molybdate; sodium selenite; zinc chloride | 1 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 2 |
| 註冊證持有商 | BAXTER HEALTHCARE LIMITED | 1 |
| 製劑類別 | 複方 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-sodium_fluoride-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單內容）**：腎臟病、膿輸尿管、類肉瘤病、副甲狀腺機能亢進、纖維性骨炎、高血鈣症、腎鈣質沉著症、磷代謝疾病、腎結石（含 SLC26A1 相關易感性）、急性尿酸腎病變、便秘、溶骨性骨轉移病灶、氟斑牙。

完整警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 會厭炎的預測僅來自模型分數，沒有臨床試驗與直接文獻，證據等級為 L5，也無法建立機轉連結。
- 氟化鈉的全身性安全邊際狹窄，且知識圖譜記錄多項腎臟與骨骼代謝相關禁忌關聯。

**若要推進需要：**
- 補齊氟化鈉的作用機轉資料。
- 取得香港仿單的警語與禁忌資訊，進行安全性篩選。
- 針對會厭炎進行體外抗菌或前臨床研究，確認是否有任何生物學依據。
- 與現行標準治療（氣道管理與抗生素）比較，評估是否有臨床需求。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Clinpro 5000 (sodium fluoride) prescribing information, Solventum US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a20d3cf0-2e1f-4191-971e-9e47936b4580) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

