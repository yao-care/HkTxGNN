---
layout: default
title: Sacubitril
parent: 僅模型預測 (L5)
nav_order: 795
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Sacubitril：預測新適應症為腦小血管病變 1 型（伴或不伴眼部異常）(brain small vessel disease 1 with or without ocu…（證據等級 L5）。原適應症：許可證資料未載明"
monitor_inn: "SACUBITRIL"
predicted_indications: ["brain small vessel disease 1 with or without ocular anomalies", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "diabetic nephropathy", "rheumatoid arthritis", "hemoglobinopathy"]
---

# Sacubitril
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

## Sacubitril：從心臟衰竭相關適應症到腦小血管病變 1 型（伴或不伴眼部異常）
{: .text-alpha }

## 一句話總結

Sacubitril 是 Entresto（沙庫巴曲／纈沙坦）的成分之一；香港的註冊張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表。
TxGNN 模型預測排名第一的新適應症為腦小血管病變，但該預測缺乏實際證據。證據最完整的是第三順位的 **糖尿病腎病變 (Diabetic Nephropathy)**，目前有 **1 個臨床試驗**（Phase 4，狀態未知）和 **15 篇文獻**，其中多數為動物實驗與綜述。

<!-- review:begin hk-lic-20261201s-sacubitril-1 -->

> **查核更正（2026-12-01）**：原文為「Sacubitril 是 Entresto（沙庫巴曲／纈沙坦）的成分之一，在香港已有 9 張有效許可證。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-sacubitril-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 許可證資料未載明 |
| 預測新適應症 | 腦小血管病變 1 型（伴或不伴眼部異常）(brain small vessel disease 1 with or without ocular anomalies) |
| TxGNN 預測分數 | 0.9958 |
| 證據等級 | L5（排名第一的預測）；糖尿病腎病變為 L3 |
| 香港上市 | 上市中（有效許可證 9 張／共 9 張） |
| 許可證數 | 9 張（有效 9 張） |
| 建議決策 | Hold（排名第一的預測）；糖尿病腎病變為 Proceed with Guardrails 的研究候選 |

> 說明：排名第一的預測缺乏任何相關證據，因此下文除了呈現前五名預測的概況外，也將證據最完整的糖尿病腎病變單獨列出。

### 前五名預測概況

| 排名 | 預測適應症 | TxGNN 分數 | 證據等級 | 建議 |
|------|-----------|-----------|---------|------|
| 1 | 腦小血管病變 1 型 | 0.9958 | L5 | Hold |
| 2 | 常染色體顯性家族性血尿－視網膜小動脈迂曲－攣縮症候群 | 0.9957 | L5 | Hold |
| 3 | 糖尿病腎病變 | 0.9950 | L3 | 研究議題（Research Question） |
| 4 | 類風濕性關節炎 | 0.9935 | L5 | Hold |
| 5 | 血紅蛋白病變 | 0.9918 | L5 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 sacubitril and valsartan（含 Sacubitril 的複方） 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Sacubitril and valsartan 含有一種腦啡肽酶（neprilysin）抑制劑 sacubitril，以及一種血管收縮素受體阻斷劑 valsartan。Sacubitril and valsartan 經由前驅藥 sacubitril 的活性代謝物 LBQ657 抑制腦啡肽酶（中性內肽酶；NEP），並經由 valsartan 阻斷血管收縮素 II 第 1 型（AT 1 ）受體。」英文原文："Sacubitril and valsartan contains a neprilysin inhibitor, sacubitril, and an angiotensin receptor blocker, valsartan. Sacubitril and valsartan inhibits neprilysin (neutral endopeptidase; NEP) via LBQ657, the active metabolite of the prodrug sacubitril, and blocks the angiotensin II type-1 (AT 1 ) receptor via valsartan."（[DailyMed: sacubitril and valsartan prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44db8114-622e-41f6-96a1-447d47b0267c)，版本日期 2026-10-30；查閱日期 2026-11-19）。Sacubitril 是 Entresto 複方（與 valsartan 合用）的一部分，作用上為腦啡肽酶（neprilysin）抑制劑前驅藥，可提升利鈉肽濃度；valsartan 則為血管收縮素 II 第一型受體阻斷劑。

**糖尿病腎病變（證據最完整）：** 阻斷腎素－血管收縮素系統是糖尿病腎病變的治療基石。Sacubitril/valsartan 在此基礎上再增加利鈉肽作用，理論上可降低腎絲球內壓、減少蛋白尿、氧化壓力、NF-κB 介導的發炎與纖維化。多項糖尿病囓齒動物研究報告了腎臟保護效果，包括腸道菌相調節與氧化壓力下降，但在 db/db 小鼠模型中效果與 valsartan 相比有差異。

**腦小血管病變 1 型與相關症候群（排名第一、第二）：** 這兩者屬 COL4A1 相關罕見疾病，涉及基底膜缺陷與血管脆弱。分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據，也無直接機轉證據。降血壓與血行動力學變化對腦血管脆弱的患者還可能帶來風險。

**類風濕性關節炎與血紅蛋白病變：** 未發現明確的機轉連結，僅為模型預測。

---

## 臨床試驗證據

以下為糖尿病腎病變（證據最完整的預測）的試驗；其他四個預測目前無相關臨床試驗登記。

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT06501651](https://clinicaltrials.gov/study/NCT06501651) | Phase 4 | 未知 | 297 | 比較 sacubitril/valsartan 與 valsartan 用於原發性高血壓合併第二型糖尿病腎病變，治療 12 週；尚無結果 |

---

## 文獻證據

以下為糖尿病腎病變相關文獻（依類型優先排序，列出 10 篇）。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [37549515](https://pubmed.ncbi.nlm.nih.gov/37549515/) | 2023 | 臨床研究（併用治療，隨機分組 112 人） | Int Immunopharmacol | nifedipine 控釋錠加 sacubitril/valsartan 用於糖尿病腎病變合併高血壓，對照組為加 valsartan |
| [29661699](https://pubmed.ncbi.nlm.nih.gov/29661699/) | 2018 | PARADIGM-HF 次分析 | Lancet Diabetes Endocrinol | 評估腦啡肽酶抑制對第二型糖尿病合併心衰竭患者腎功能的影響 |
| [40416927](https://pubmed.ncbi.nlm.nih.gov/40416927/) | 2025 | 臨床影像研究 | Diabetes Metab Syndr Obes | 以 BOLD-MRI 評估 sacubitril/valsartan 對糖尿病腎病變患者的腎臟保護 |
| [37625003](https://pubmed.ncbi.nlm.nih.gov/37625003/) | 2023 | Review | Diabetes Care | 糖尿病腎病變治療支柱的最新進展 |
| [35165832](https://pubmed.ncbi.nlm.nih.gov/35165832/) | 2022 | Review | Curr Hypertens Rep | 新型降壓藥物與高血壓靶器官損傷的緩解 |
| [35992034](https://pubmed.ncbi.nlm.nih.gov/35992034/) | 2022 | 動物實驗（大鼠） | Diabetes Metab Syndr Obes | 透過抑制 NLRP3 發炎體路徑，改善早期糖尿病腎病變進展 |
| [36589853](https://pubmed.ncbi.nlm.nih.gov/36589853/) | 2022 | 動物實驗（小鼠） | Front Endocrinol | 改善糖尿病腎病變並調節腸道菌相 |
| [32596035](https://pubmed.ncbi.nlm.nih.gov/32596035/) | 2020 | 動物實驗（大鼠） | PeerJ | LCZ696 抑制氧化壓力、NF-κB 發炎與腎絲球硬化 |
| [33870733](https://pubmed.ncbi.nlm.nih.gov/33870733/) | 2021 | 動物實驗（db/db 與 KKAy 小鼠） | Am J Physiol Renal Physiol | 與 valsartan 相比，在不同小鼠模型中效果有差異 |
| [40635044](https://pubmed.ncbi.nlm.nih.gov/40635044/) | 2025 | 細胞實驗 | Eur J Med Res | LCZ696 經 Nrf2/HO-1 路徑改善高糖誘導的人類足細胞氧化壓力損傷 |

其他預測的文獻狀況：腦小血管病變僅有 1 篇文獻（PMID 37169551，主題為系統性右心室衰竭，與該疾病無關）；類風濕性關節炎僅有 1 篇個案報告（PMID 42266390，為 golimumab 相關心肌炎，不支持 sacubitril 的療效）；其餘兩個預測無相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-64630 | ENTRESTO TABLETS 200MG | 複方 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-64631 | ENTRESTO TABLETS 50MG | 複方 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-64632 | ENTRESTO TABLETS 100MG | 複方 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-65170 | ENTRESTO TABLETS 100MG (SINGAPORE) | 複方 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-65171 | ENTRESTO TABLETS 50MG (SINGAPORE) | 複方 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |

上表列出其中 5 張（共 9 張）。

<!-- licenses:end -->

以上僅列出部分；香港含本藥成分的許可證皆為複方（張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表），皆由 Novartis Pharmaceuticals (HK) Limited 持有。

<!-- review:begin hk-lic-20261124b-sacubitril-1 -->

> **查核更正（2026-12-01）**：原文為「以上僅列出 5 張，共有 9 張有效單方許可證，皆由 Novartis Pharmaceuticals (HK) Limited 持有。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證皆為複方；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。 2026-12-01 更新：拿掉寫死的許可證張數與狀態字樣，最新情況見本頁快速總覽與許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-sacubitril-1 -->

---

<!-- review:begin hk-lf-20261225-sacubitril-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Sacubitril 在資料中有 9 項註冊，其中 9 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | sacubitril (as sacubitril valsartan sodium salt complex); valsartan (as sacubitril valsartan sodium salt complex) | 9 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 9 |
| 製劑類別 | 複方 | 9 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 9 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-sacubitril-1 -->

## 安全性考量

- **藥物交互作用**：共查得 6 項中度交互作用，包括 nitisinone、rosuvastatin、simvastatin、cobicistat、revefenacin、alpelisib。

其他警語與禁忌症資料請參考原廠仿單。針對預測適應症的特別考量：
- 腦小血管病變患者的腦血管脆弱，降血壓與血行動力學變化需謹慎評估。
- 糖尿病腎病變族群需監測高血鉀、低血壓與 eGFR 下降。

---

## 結論與下一步

**決策：**
- 排名第一至第二、第四、第五的預測（腦小血管病變、家族性血尿症候群、類風濕性關節炎、血紅蛋白病變）：**Hold**
- 糖尿病腎病變：**Proceed with Guardrails**（作為研究議題持續追蹤）

**理由：**
- 前述四個預測僅有模型分數，沒有相關的臨床試驗或文獻支持，機轉上也缺乏連結，且腦血管脆弱族群有潛在安全疑慮。
- 糖尿病腎病變有 1 個 Phase 4 隨機對照試驗（狀態未知，無結果）、多項動物實驗和少量臨床研究，機轉合理（RAAS 阻斷加利鈉肽增強），證據等級為 L3，尚無已完成的 Phase 3 腎臟結局試驗。

**若要推進需要：**
- 確認 NCT06501651 的試驗狀態並取得結果
- 以 eGFR、白蛋白尿等腎臟結局指標評估療效，並蒐集高血鉀、低血壓與 eGFR 下降的安全性數據
- 補充詳細的作用機轉資料與香港核准適應症、仿單警語及禁忌症
- 如考慮腦小血管病變，須先建立機轉依據與血壓相關安全性評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: sacubitril and valsartan prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44db8114-622e-41f6-96a1-447d47b0267c) |
| 2026-12-01 | 「以上僅列出 5 張，共有 9 張有效單方許可證，皆由 Novartis Phar」→「以上僅列出部分；香港含本藥成分的許可證皆為複方（張數與有效張」 | 更正（2026-12-01 修訂，前版保留於紀錄） | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-01 | 「已有 9 張有效許可證」→ 指向快速總覽與許可證表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 9 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

