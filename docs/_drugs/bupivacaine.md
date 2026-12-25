---
layout: default
title: Bupivacaine
parent: 僅模型預測 (L5)
nav_order: 137
drugbank_id: DB00297
evidence_level: L5
indication_count: 4
monitor_inn: "Bupivacaine"
predicted_indications: ["acrodermatitis chronica atrophicans", "neonatal dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "amyopathic dermatomyositis"]
last_modified_at: 2026-11-24
description: "Bupivacaine：預測新適應症為慢性萎縮性肢端皮膚炎 (acrodermatitis chronica atrophicans)（證據等級 L5）。香港藥劑製品註冊：9 張（有效 9 張）"
---

# Bupivacaine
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

## Bupivacaine：局部麻醉藥（鈉離子通道阻斷劑） → 慢性萎縮性肢端皮膚炎 (acrodermatitis chronica atrophicans)
{: .text-alpha }

## 一句話總結

Bupivacaine 是一種醯胺類局部麻醉藥，在香港以注射劑型上市。
TxGNN 模型預測它可能對**慢性萎縮性肢端皮膚炎 (acrodermatitis chronica atrophicans)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 慢性萎縮性肢端皮膚炎 (acrodermatitis chronica atrophicans) |
| TxGNN 預測分數 | 0.9923 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 9 張／共 9 張） |
| 許可證數 | 9 張（有效 9 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Bupivacaine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「局部麻醉劑阻斷神經衝動的產生與傳導，推測是藉由提高神經電興奮的閾值、減緩神經衝動的傳播，以及降低動作電位的上升速率。一般而言，麻醉的進展與受影響神經纖維的直徑、髓鞘化程度及傳導速度有關。」英文原文："Local anesthetics block the generation and the conduction of nerve impulses presumably by increasing the threshold for electrical excitation in the nerve, by slowing the propagation of the nerve impulse, and by reducing the rate of rise of the action potential. In general, the progression of anesthesia is related to the diameter, myelination, and conduction velocity of affected nerve fibers."（[DailyMed: Exparel (bupivacaine) prescribing information, Pacira Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bb5a9e59-0f51-11df-8a39-0800200c9a66)，版本日期 2026-11-09；查閱日期 2026-11-19）。一般認為 Bupivacaine 屬醯胺類局部麻醉藥，作用於電壓門控鈉離子通道，但這並非本次整理資料所提供的內容，僅作背景說明。

慢性萎縮性肢端皮膚炎是 Borrelia 感染的晚期皮膚表現，治療核心是抗生素。局部麻醉藥的鈉離子通道阻斷作用對處理潛在感染沒有已知角色。因此，就現有資料而言，**找不到足以支持此預測的機轉連結**。0.9923 的分數只是模型輸出，較可能反映模型對皮膚炎類疾病的相近性，而非臨床證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-bupivacaine-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Bupivacaine 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02790099](https://clinicaltrials.gov/study/NCT02790099) | Comparison of Surgical Rectus Sheath Block and Intrathecal Morphine | Phase 4 | Completed | 144 | Department of Obstetrics and Gynaecology, Queen Mary Hospital | 2014-09 – 2016-06 |
| [NCT04003506](https://clinicaltrials.gov/study/NCT04003506) | Effectiveness of Adductor Canal Block Using Liposomal Bupivacaine | Phase 4 | Unknown | 90 | Queen Mary Hospital | 2024-03-01 – 2026-10 |
| [NCT05118399](https://clinicaltrials.gov/study/NCT05118399) | Analgesic Effect of Liposomal Bupivacaine | Phase 4 | Completed | 80 | The University of Hong Kong | 2021-11-15 – 2023-03-08 |
| [NCT04928664](https://clinicaltrials.gov/study/NCT04928664) | Continuous vs Liposomal Bupivacaine Interscalene Block for Proximal Humeral Fracture (CLIP) | Phase 4 | Completed | 78 | Queen Mary Hospital · The University of Hong Kong | 2020-09-09 – 2026-03-05 |
| [NCT06740214](https://clinicaltrials.gov/study/NCT06740214) | Analgesic Efficacy of Different Liposomal Bupivacaine Doses in the Adductor Canal Block for Total Knee Arthroplasty | Phase 3 | Recruiting | 177 | The University of Hong Kong | 2025-09-04 – 2028-06-30 |
| [NCT06235606](https://clinicaltrials.gov/study/NCT06235606) | Liposomal Bupivacaine With Standard Bupivacaine Versus Dexmedetomidine With Standard Bupivacaine | Phase 3 | Completed | 96 | The University of Hong Kong | 2024-05-08 – 2026-02-05 |
| [NCT05084573](https://clinicaltrials.gov/study/NCT05084573) | Continuous Interscalene Block vs Liposomal Bupivacaine After Proximal Humerus Fracture Surgery | Phase 3 | Unknown | 92 | Queen Mary Hospital | 2020-08-01 – 2023-03-31 |
| [NCT07665762](https://clinicaltrials.gov/study/NCT07665762) | Liposomal Bupivacaine Plus Plain Bupivacaine Versus Dexamethasone Plus Plain Bupivacaine in the Supraclavicular Brachial Plexus Block in Patients With… | Phase 3 | Recruiting | 90 | Queen Mary Hospital | 2026-08-04 – 2029-03-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 8 項，表中列出 8 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-bupivacaine-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68545 | BUPIVACAINE HYPERBARIC SINTETICA SOLUTION FOR INJECTION 20MG/4ML | 單一成分 | MEKIM LTD | 有效 |
| HK-64812 | BUPIVACAINE FOR SPINAL ANAESTHESIA AGUETTANT SOLUTION FOR INJECTION 5MG/ML | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |
| HK-63247 | REGIVELL SOLUTION FOR INJECTION 20MG/4ML | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |
| HK-42437 | MARCAIN SPINAL HEAVY INJ 0.5% | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-35573 | MARCAIN POLYAMP DUOFIT 0.25% | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |

上表列出其中 5 張（共 9 張）。

<!-- licenses:end -->

本地資料共有多張有效單方許可證，上表僅列出其中 5 張。

<!-- review:begin hk-lf-20261225-bupivacaine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Bupivacaine 在資料中有 9 項註冊，其中 9 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | bupivacaine hydrochloride | 8 |
| 有效成分組合（註冊名單原文） | adrenaline (as bitartrate); bupivacaine hydrochloride | 1 |
| 註冊證持有商 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 4 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 2 |
| 註冊證持有商 | MEKIM LTD | 1 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 1 |
| 註冊證持有商 | HEALTHCARE PHARMASCIENCE LIMITED | 1 |
| 製劑類別 | 單一成分 | 8 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 9 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-bupivacaine-1 -->

## 安全性考量

- **藥物交互作用**：本次資料共查得 56 筆交互作用紀錄，其中分級為中度者包括 Aprepitant、Morphine (liposomal)；其餘多數（如 Pantoprazole、Omeprazole、Vancomycin、Atropine、Prednisone、Simvastatin、Ondansetron、Dexamethasone 等）分級未明。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何直接研究此疾病的臨床試驗或文獻，證據等級為 L5，且機轉上找不到合理連結。慢性萎縮性肢端皮膚炎的根本處置為抗生素，局部麻醉藥不針對病因。

**若要推進需要：**
- 補充 Bupivacaine 的作用機轉資料，並釐清與該疾病之間是否存在可驗證的生物學連結
- 取得香港衛生署仿單的警語與禁忌症
- 進行系統性文獻檢索，確認是否有任何針對此疾病的病例報告或前臨床研究
- 若僅考慮症狀緩解（如局部疼痛），需另行定義臨床目標，且不應視為疾病治療

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Exparel (bupivacaine) prescribing information, Pacira Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bb5a9e59-0f51-11df-8a39-0800200c9a66) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 9 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 8 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

