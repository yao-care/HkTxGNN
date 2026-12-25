---
layout: default
title: Triamterene
parent: 僅模型預測 (L5)
nav_order: 904
evidence_level: L5
indication_count: 5
monitor_inn: "TRIAMTERENE"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome", "chronic pulmonary heart disease"]
last_modified_at: 2026-11-24
description: "Triamterene：預測新適應症為惡性高血壓腎病變 (malignant hypertensive renal disease)（證據等級 L5）。原適應症：知識圖譜中記錄的關聯為高血壓、充血性心臟衰竭"
---

# Triamterene
{: .fs-9 }

證據等級: **L5** | 預測適應症: **5** 個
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

## Triamterene：從高血壓與充血性心臟衰竭到惡性高血壓腎病變
{: .text-alpha }

## 一句話總結

Triamterene 是一種保鉀利尿劑，知識圖譜中記錄的原適應症為高血壓與充血性心臟衰竭。
TxGNN 模型預測它可能對**惡性高血壓腎病變 (malignant hypertensive renal disease)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜中記錄的關聯為高血壓、充血性心臟衰竭（香港許可證資料未載明核准適應症文字） |
| 預測新適應症 | 惡性高血壓腎病變 (malignant hypertensive renal disease) |
| TxGNN 預測分數 | 0.9989 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

Triamterene 一般被歸類為保鉀利尿劑（透過阻斷上皮鈉通道 ENaC），可透過控制血壓與體液量間接影響高血壓相關疾病，但此機轉描述並非來自本報告所整理的資料欄位，需另行查證。ChEMBL（EMBL-EBI）收錄的 Triamterene 作用機轉（非官方翻譯）：「Amiloride 敏感性鈉通道，ENaC 阻斷劑」。英文原文："Amiloride-sensitive sodium channel, ENaC blocker"（[ChEMBL CHEMBL585 (triamterene): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL585)，CC BY-SA 3.0；查閱日期 2026-11-19）。

惡性高血壓腎病變是嚴重高血壓造成的腎臟損傷。此分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。

此外，惡性高血壓合併腎功能受損時，保鉀利尿劑有高血鉀的風險，實際應用需非常謹慎。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

（備註：其他預測適應症中，肺高壓與慢性肺心症各有 2 篇文獻，但並未直接研究惡性高血壓腎病變，因此不計入本適應症的證據。）

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-39897 | APO-TRIAZIDE TAB 50/25MG | 複方 | HIND WING CO LTD | 有效 |

<!-- licenses:end -->

此許可證的品名顯示為含 triamterene 與另一利尿成分的製劑，註冊名單成分欄亦列為複方；其內容不能用來說明單方 triamterene 的核准狀態。

<!-- review:begin hk-lic-20261124d-triamterene-1 -->

> **查核更正（2026-11-24）**：原文為「，但資料中分類為單一成分；」。已更正：依衞生署藥物辦公室註冊名單的成分欄（activeIng，以「;」分隔），原句的單一成分／複方說法跟註冊名單不符（事實層原本以「;;」切成分，每張都算成單一成分；2026-11-24 起依本站成分欄切分）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124d-triamterene-1 -->

<!-- review:begin hk-lf-20261225-triamterene-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Triamterene 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | hydrochlorothiazide; triamterene | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-triamterene-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關聯（非仿單內容）**：肝衰竭、腎臟疾病、無尿、胰臟炎、肝病、膽囊疾病、全身性紅斑性狼瘡、糖尿病（第 1 型與第 2 型）、糖尿病酮酸中毒、高尿酸血症、痛風、副甲狀腺機能亢進、肝昏迷、肝性腦病變、新生兒黃疸、高鈣血症、腎鈣質沉著症、腎結石、急性尿酸腎病變、葉酸缺乏性貧血、酸中毒與乳酸中毒等。
- **藥物交互作用**：資料庫共查得 100 筆，以下為部分示例。
  - 重大：檸檬酸鉀（Potassium citrate），高血鉀風險。
  - 中度：Hydrocortisone、Dexamethasone、Betamethasone、Triamcinolone、Budesonide、Metformin、Bupropion、Morphine、Canagliflozin、Dapagliflozin、Bisacodyl 等。
  - 輕微：Famotidine、Ranitidine、Cimetidine、Doxycycline、Minocycline。

仿單的警語與禁忌資料未取得，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗或文獻直接研究 triamterene 於惡性高血壓腎病變，證據等級僅為 L5（模型預測）。
- 該疾病常伴隨腎功能受損，而知識圖譜中腎臟疾病、無尿屬於禁忌關聯，加上高血鉀風險，安全疑慮明顯。

**若要推進需要：**
- 取得 triamterene 的作用機轉資料與香港仿單的警語、禁忌內容
- 針對惡性高血壓腎病變進行系統性文獻檢索，確認是否有直接研究
- 評估高血鉀與腎功能惡化風險，並釐清與既有高血壓適應症相比有何差異化價值
- 如有進一步研究計畫，先設計以腎功能與血鉀監測為核心的小型探索性研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-20 | "目前缺乏詳細的作用機轉資料。Triamterene 一般被歸類為保鉀利尿劑（透過阻斷上皮鈉通道 ENaC），可透過控制血壓與體液量間接影響高血壓相關疾病，但此機轉描述並非來自本報告所整理的資料欄位，需另行查證。" replaced with a sourced mechanism-of-action statement | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL585 (triamterene): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL585) |
| 2026-11-24 | 「，但資料中分類為單一成分；」→「，註冊名單成分欄亦列為複方；」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

