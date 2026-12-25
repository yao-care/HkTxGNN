---
layout: default
title: Dihydrocodeine
parent: 僅模型預測 (L5)
nav_order: 277
drugbank_id: DB01551
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "Dihydrocodeine"
predicted_indications: ["nasal cavity disease", "allergic urticaria", "papillary conjunctivitis", "faucial diphtheria", "cervical disc degenerative disorder", "headache disorder", "cold urticaria", "trigeminal autonomic cephalalgia"]
description: "Dihydrocodeine：預測新適應症為鼻腔疾病 (nasal cavity disease)（證據等級 L5）。香港藥劑製品註冊：11 張（有效 11 張）"
---

# Dihydrocodeine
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

## Dihydrocodeine: 鼻腔疾病 (nasal cavity disease)
{: .text-alpha }

## 一句話總結

Dihydrocodeine 是一種鴉片類鎮咳／止痛藥，原本用於過敏性鼻炎、咽炎、感冒等上呼吸道症狀。
TxGNN 模型預測它可能對**鼻腔疾病 (Nasal Cavity Disease)** 有效，但目前**沒有臨床試驗與文獻**支持，僅屬模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 鼻腔疾病 (nasal cavity disease) |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 11 張／共 11 張） |
| 許可證數 | 11 張（有效 11 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Dihydrocodeine 作用機轉（非官方翻譯）：「μ 類鴉片受體促效劑」。英文原文："Mu opioid receptor agonist"（[ChEMBL CHEMBL2062266 (dihydrocodeine bitartrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2062266)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據已知資訊，Dihydrocodeine 是鴉片類鎮咳／止痛藥，透過中樞 mu-opioid 受體作用，可緩解咳嗽與疼痛等症狀，但這個機轉無法直接解釋對鼻腔疾病的療效。

鼻腔疾病的預測分數（0.9999）來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。

其他預測適應症也顯示類似狀況：
- **急性喉咽炎**（0.9999）：與已知的咽炎、鼻咽炎適應症高度相近，較像既有適應症的延伸。
- **過敏性蕁麻疹、寒冷性蕁麻疹**：鴉片類可能引起組織胺釋放，作用方向可能是不良反應而非治療。
- **頭痛疾患**（0.9926）：止痛機轉合理，但現有文獻間接，且鴉片類有藥物過度使用性頭痛風險。這是唯一有文獻（2 篇）的預測，證據等級為 L4，建議定位為研究問題。
- 其餘（乳頭狀結膜炎、咽白喉、頸椎椎間盤退化、三叉自主神經性頭痛）僅為模型預測，缺乏支持。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

針對首要預測（鼻腔疾病）目前無相關文獻。

下表為排名第 7 的預測「頭痛疾患」的間接文獻，僅供參考：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [11915306](https://pubmed.ncbi.nlm.nih.gov/11915306/) | 2002 | 個案系列 | Nihon Arukoru Yakubutsu Igakkai zasshi | 含 dihydrocodeine 的鎮咳糖漿在日本曾有濫用與依賴問題，並非治療頭痛的證據 |
| [28521551](https://pubmed.ncbi.nlm.nih.gov/28521551/) | 2017 | Review | J Pain Palliat Care Pharmacother | Cochrane 系統性回顧的季度整理，與本藥關聯間接 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65861 | VICK-DICOT TABLETS 30MG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-57588 | DICODEIN TAB 30MG | 單一成分 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL… | 有效 |
| HK-54981 | REUTOO SYRUP 10MG/5ML | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-57139 | DICODEIN ORAL SOLUTION 15MG/5ML | 單一成分 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL… | 有效 |
| HK-55815 | PARACODONE TAB | 複方 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL… | 有效 |

上表列出其中 5 張（共 11 張）。

<!-- licenses:end -->

香港含本藥成分的許可證包括單一成分與複方製劑，上表僅列部分；張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。

<!-- review:begin hk-lic-20261124b-dihydrocodeine-1 -->

> **查核更正（2026-11-24）**：原文為「共 11 張有效單方許可證（上表僅列 5 張），無已註銷者。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證包括單一成分與複方製劑；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-dihydrocodeine-1 -->

---

<!-- review:begin hk-lf-20261225-dihydrocodeine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Dihydrocodeine 在資料中有 11 項註冊，其中 11 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | chlorphenamine maleate; dihydrocodeine tartrate; guaifenesin; methylephedrine hydrochloride | 6 |
| 有效成分組合（註冊名單原文） | dihydrocodeine tartrate | 4 |
| 有效成分組合（註冊名單原文） | dihydrocodeine tartrate; paracetamol | 1 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 3 |
| 註冊證持有商 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL LABORATORIES LIMITED | 3 |
| 註冊證持有商 | VAST RESOURCES PHARMACEUTICAL LTD | 2 |
| 註冊證持有商 | HEALTHCARE PHARMASCIENCE LIMITED | 2 |
| 註冊證持有商 | HANG LUNG TRADING (H.K.) CO | 1 |
| 製劑類別 | 複方 | 7 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 11 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-dihydrocodeine-1 -->

## 安全性考量

- **知識圖譜標示的相關疾病風險**（來自圖譜關聯，非仿單文字）：高血壓、肝衰竭、癲癇、慢性阻塞性肺病、腎臟疾病、胰臟炎、消化性潰瘍、發炎性腸病、糖尿病酮酸中毒、良性攝護腺肥大、甲狀腺功能低下、物質濫用／依賴、冠狀動脈疾病、心肌梗塞等。
- **藥物交互作用**：共查得 100 筆，以下為部分範例。
  - 嚴重 (Major)：Alvimopan、Bupropion
  - 中度 (Moderate)：Aprepitant、Atropine、Cimetidine、Dexamethasone、Loperamide、Glycopyrronium 等
- **濫用與依賴風險**：文獻指出含 dihydrocodeine 的鎮咳製劑曾出現濫用與依賴。

其他警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 首要預測（鼻腔疾病）雖然分數很高，但沒有任何臨床試驗或文獻，且很可能是與原適應症相鄰所致的模型效應，證據等級僅 L5。
- 鴉片類藥物有依賴、濫用與多項疾病相關風險，在缺乏療效證據下不宜推進。

**若要推進需要：**
- 取得 DrugBank 的作用機轉資料，建立鼻腔疾病的機轉連結
- 取得香港仿單的警語與禁忌症，完成安全性篩選
- 補齊許可證的劑型與核准適應症資料
- 若有興趣，可將「頭痛疾患」作為研究問題，另行評估療效與藥物過度使用性頭痛的風險

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「共 11 張有效單方許可證（上表僅列 5 張），無已註銷者。」→「香港含本藥成分的許可證包括單一成分與複方製劑，上表僅列部分；」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL2062266 (dihydrocodeine bitartrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2062266) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 11 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

