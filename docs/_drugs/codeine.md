---
layout: default
title: Codeine
parent: 僅模型預測 (L5)
nav_order: 225
drugbank_id: DB00318
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "CODEINE"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia", "allergic urticaria"]
description: "Codeine：預測新適應症為鼻腔疾病 (nasal cavity disease)（證據等級 L5）。香港藥劑製品註冊：345 張（有效 331 張）"
---

# Codeine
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

## Codeine: 鼻腔疾病 (nasal cavity disease)
{: .text-alpha }

## 一句話總結

Codeine（可待因）是一種鴉片類藥物，原本用於過敏性鼻炎、血管運動性鼻炎、咽炎、感冒、鼻咽炎及頭痛等症狀的處理。
TxGNN 模型預測它可能對**鼻腔疾病 (Nasal Cavity Disease)** 有效，但目前**沒有臨床試驗**，只有 **1 篇個案報告**，且該報告描述的是不良事件而非療效，證據非常薄弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 鼻腔疾病 (nasal cavity disease) |
| TxGNN 預測分數 | 0.9993 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 331 張／共 345 張） |
| 許可證數 | 345 張（有效 331 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Codeine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Codeine sulfate 是一種對 mu-類鴉片受體具相對選擇性的類鴉片促效劑，但其親和力遠弱於 morphine。有推測認為 codeine 的止痛特性來自其轉化為 morphine，但確切的止痛作用機轉仍不清楚。」英文原文："Codeine sulfate is an opioid agonist relatively selective for the mu-opioid receptor, but with a much weaker affinity than morphine. The analgesic properties of codeine have been speculated to come from its conversion to morphine, although the exact mechanism of analgesic action remains unknown."（[DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293)，版本日期 2026-01-16；查閱日期 2026-11-19）。根據已知資訊，Codeine 是一種鴉片類鎮咳止痛成分，常見於複方咳嗽糖漿與感冒藥中，在上呼吸道症狀（如鼻炎、咽炎、感冒）的症狀緩解上已有使用經驗。

鼻腔疾病與已知的鼻炎、鼻咽炎屬於相近的上呼吸道病症，這很可能是模型給出高分的主因。換句話說，此分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而不是生物學證據，也不是對鼻腔疾病的療效訊號。

需要特別說明：Codeine 的鎮咳與輕度抗分泌作用，頂多是症狀緩解，並非疾病治療。目前沒有證據顯示它可用於結構性鼻腔疾病。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [17315836](https://pubmed.ncbi.nlm.nih.gov/17315836/) | 2007 | Case report | Ear, Nose & Throat Journal | 一名 21 歲男性的單側鼻石，核心為包裹在尼龍中的可待因與鴉片混合物（「opioma」）。此為異物事件，並非治療效果 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-05439 | CODEINE PHOSPHATE SYRUP 0.5% | 單一成分 | NEOCHEM PHARMACEUTICAL LABORATORIES LTD. | 有效 |
| HK-64952 | CODEINE PHOSPHATE LINCTUS 12.5MG/5ML | 單一成分 | MARCHING PHARMACEUTICAL LIMITED | 有效 |
| HK-39770 | COUGH-C SYRUP 23.5MG/5ML | 單一成分 | MARCHING PHARMACEUTICAL LIMITED | 有效 |
| HK-12716 | CODEINE PHOSPHATE TAB 30MG | 單一成分 | SYNCO (H.K.) LIMITED | 有效 |
| HK-33414 | CO-CODAMOL TAB | 複方 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |

上表列出其中 5 張（共 345 張）。

<!-- licenses:end -->

（含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表；以上列出前 5 張。）

<!-- review:begin hk-lic-20261117-codeine-1 -->

> **查核更正（2026-11-24）**：原文為「共 20 張有效單方許可證，」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-codeine-1 -->

---

<!-- review:begin hk-lf-20261225-codeine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Codeine 在資料中有 345 項註冊，其中 331 項仍在現行名單，14 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | codeine phosphate; ephedrine hydrochloride; promethazine hydrochloride | 179 |
| 有效成分組合（註冊名單原文） | chlorphenamine maleate; cocillana liquid extract; codeine phosphate; ephedrine hydrochloride; senega liquid extract; squill liquid extract | 42 |
| 有效成分組合（註冊名單原文） | chlorphenamine maleate; codeine phosphate; ephedrine hydrochloride | 22 |
| 有效成分組合（註冊名單原文） | ammonium chloride; chlorphenamine maleate; codeine phosphate; ephedrine hydrochloride | 20 |
| 有效成分組合（註冊名單原文） | bromhexine hydrochloride; codeine phosphate; diphenhydramine hydrochloride; ephedrine hydrochloride; papaverine hydrochloride | 13 |
| 有效成分組合（註冊名單原文） | chlorphenamine maleate; codeine phosphate; guaifenesin; papaverine hydrochloride | 6 |
| 有效成分組合（註冊名單原文） | 其餘 29 項 | 49 |
| 註冊證持有商 | MARCHING PHARMACEUTICAL LIMITED | 76 |
| 註冊證持有商 | ADVANCE PHARMACEUTICAL COMPANY LIMITED | 76 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 29 |
| 註冊證持有商 | LOYAL ADVANCE LIMITED | 25 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 23 |
| 註冊證持有商 | 其餘 13 項 | 102 |
| 製劑類別 | 複方 | 327 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 331 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-codeine-1 -->

## 安全性考量

- **知識圖譜中的禁忌疾病（非仿單內容）**：高血壓、肝衰竭與肝病、癲癇、失眠、慢性阻塞性肺病（COPD）、焦慮症、卟啉症、腎臟疾病、胰臟炎、膽囊疾病、血小板低下、甲狀腺低下、消化性潰瘍、發炎性腸道疾病、精神病性疾病等。
- **藥物交互作用**：共查得 100 筆，以下為部分範例。
  - 重度：Alvimopan、Bupropion
  - 中度：Atropine、Cimetidine、Dexamethasone、Loperamide、Glycopyrronium、Granisetron 等
- **與預測適應症相關的額外風險**：文獻顯示 Codeine 會直接刺激肥大細胞釋放組織胺，可引起蕁麻疹等過敏反應。

仿單中的警語與禁忌資料尚未取得，完整安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高（0.9993），但很可能反映的是與既有鼻炎、鼻咽炎適應症的相近性。唯一的文獻是描述異物鼻石的個案報告，並未顯示療效，因此實質證據仍等同於僅有模型預測。

**若要推進需要：**
- 釐清「鼻腔疾病」的具體臨床範疇（如鼻塞、鼻分泌物、鼻息肉等），並定義想達成的症狀目標
- 補齊作用機轉資料，以及香港仿單的警語、禁忌與核准適應症
- 搜尋或設計針對鼻腔症狀的對照研究，以評估療效
- 評估鴉片類藥物的依賴、呼吸抑制與過敏風險，與現有替代療法比較後再決定是否推進

---

**補充：其他預測適應症（供參考）**

| 預測適應症 | TxGNN 分數 | 證據等級 | 建議 | 說明 |
|-----------|-----------|---------|------|------|
| 三叉自律神經頭痛 | 0.9943 | L4 | Hold | 叢集性頭痛一般不建議使用鴉片類藥物，現有文獻未評估 Codeine 療效 |
| 過敏性蕁麻疹 | 0.9937 | L4 | Hold | 文獻顯示 Codeine 會誘發蕁麻疹，屬安全性疑慮，不支持作為治療用途 |

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「共 20 張有效單方許可證，」→「含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 331 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

