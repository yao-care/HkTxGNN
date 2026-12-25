---
layout: default
title: Glycine
parent: 僅模型預測 (L5)
nav_order: 421
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "GLYCINE"
predicted_indications: ["nasal cavity disease"]
description: "Glycine：預測新適應症為鼻腔疾病 (nasal cavity disease)（證據等級 L5）。香港藥劑製品註冊：40 張（有效 40 張）"
---

# Glycine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Glycine: 鼻腔疾病 (nasal cavity disease)
{: .text-alpha }

## 一句話總結

Glycine（甘胺酸）是一種胺基酸，原適應症為過敏性鼻炎、血管運動性鼻炎、咽炎、感冒等上呼吸道疾病。
TxGNN 模型預測它可能對**鼻腔疾病 (Nasal Cavity Disease)** 有效，但目前僅有模型預測，**沒有直接相關的臨床試驗**，檢索到的 2 篇文獻也與甘胺酸的治療用途無關。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 鼻腔疾病 (nasal cavity disease) |
| TxGNN 預測分數 | 0.9985 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 40 張／共 40 張） |
| 許可證數 | 40 張（有效 40 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。根據已知資訊，甘胺酸是多種胺基酸輸液與沖洗液的成分，無法由現有資料建立它與鼻腔疾病之間的具體生物學路徑。

高分的可能原因在於 TxGNN 模型（深度學習）從相關疾病之間學到的相似性：甘胺酸的原適應症（過敏性鼻炎、血管運動性鼻炎、鼻炎、鼻咽炎）本身就屬於鼻腔相關疾病，與「鼻腔疾病」在疾病分類上相近，因此模型給出高分。分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病間相似性，不等於生物學或藥理證據。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT01806675](https://clinicaltrials.gov/study/NCT01806675) | Phase 1/2 | 完成 | 25 | 以 18F-FPPRGD2 PET 影像評估癌症患者的血管新生標記，並非測試甘胺酸，與鼻腔疾病無明顯關聯 |

此試驗經評估為不相關，不構成對本預測的支持。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [7771054](https://pubmed.ncbi.nlm.nih.gov/7771054/) | 1995 | 基礎研究（動物組織） | Veterinary Pathology | 牛鼻黏膜在正常與皰疹病毒感染下的凝集素組織化學比較，未涉及甘胺酸 |
| [29607903](https://pubmed.ncbi.nlm.nih.gov/29607903/) | 2018 | 基礎研究（藥物遞送材料） | Chemical & Pharmaceutical Bulletin | 寡聚精胺酸–聚合物作為鼻腔黏膜疫苗佐劑的研究，未涉及甘胺酸作為治療藥物 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-29270 | GLYCINE-TUR SOLUTION FOR IRRIGATION 1.5% | 單一成分 | LUEN CHEONG HONG LTD | 有效 |
| HK-68234 | VIQUPRIN TABLETS | 複方 | FP HEALTHCARE LIMITED | 有效 |
| HK-34034 | CARDIPRIN 100 TAB 100MG | 複方 | RECKITT BENCKISER HONG KONG LTD | 有效 |
| HK-57540 | AMINOL-S INJ | 複方 | WINGS PHARMACEUTICAL LTD | 有效 |
| HK-62100 | AMINOGEN-S SOLUTION FOR INFUSION | 複方 | WINGS PHARMACEUTICAL LTD | 有效 |

上表列出其中 5 張（共 40 張）。

<!-- licenses:end -->

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以上僅列出部分許可證。多數為胺基酸輸液類產品，並非鼻腔用途。

<!-- review:begin hk-lic-20261117-glycine-1 -->

> **查核更正（2026-11-24）**：原文為「共 20 張有效許可證（皆為單方），以上僅列出 5 張。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-glycine-1 -->

<!-- review:begin hk-lf-20261225-glycine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Glycine 在資料中有 40 項註冊，其中 40 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | arginine hydrochloride; glycine; histidine hydrochloride; isoleucine; leucine; lysine hydrochloride; methionine; phenylalanine; sorbitol; threonine; tryptophan; valine | 4 |
| 有效成分組合（註冊名單原文） | alanine; arginine; calcium chloride; fish oil; glucose; glycine; histidine; isoleucine; leucine; lysine (as acetate); magnesium sulfate; methionine; olive oil, refined; phenylalanine; potassium chloride; proline; serine; sodium acetate; sodium glycerophosphate; soya oil; taurine; threonine; triglycerides medium-chain; tryptophan; tyrosine; valine; zinc sulfate | 3 |
| 有效成分組合（註冊名單原文） | alanine; arginine; aspartic acid; calcium chloride dihydrate; glucose (as monohydrate); glutamic acid; glycine; histidine (as hydrochloride); isoleucine; leucine; lysine (as hydrochloride); magnesium acetate tetrahydrate; methionine; omega-3-acid triglycerides; phenylalanine; potassium acetate; proline; serine; sodium acetate trihydrate; sodium chloride; sodium dihydrogen phosphate dihydrate; sodium hydroxide; soya oil; threonine; triglycerides medium-chain; tryptophan; valine; zinc acetate dihydrate | 3 |
| 有效成分組合（註冊名單原文） | aspirin; glycine | 2 |
| 有效成分組合（註冊名單原文） | arginine hydrochloride; glycine; histidine hydrochloride dihydrate; isoleucine; leucine; lysine hydrochloride dihydrate; methionine; phenylalanine; sorbitol; threonine; tryptophan; valine | 2 |
| 有效成分組合（註冊名單原文） | alanine; arginine hydrochloride; cysteine hydrochloride monohydrate; glycine; histidine hydrochloride monohydrate; isoleucine; leucine; lysine hydrochloride; methionine; phenylalanine; proline; serine; threonine; tryptophan; valine | 2 |
| 有效成分組合（註冊名單原文） | 其餘 22 項 | 24 |
| 註冊證持有商 | B. BRAUN MEDICAL (HK) LTD | 9 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 8 |
| 註冊證持有商 | BAXTER HEALTHCARE LIMITED | 7 |
| 註冊證持有商 | OTSUKA PHARMACEUTICAL (H.K.) LIMITED | 6 |
| 註冊證持有商 | FALKAN MEDICAL LIMITED | 4 |
| 註冊證持有商 | 其餘 4 項 | 6 |
| 製劑類別 | 複方 | 39 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 40 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-glycine-1 -->

## 安全性考量

- **知識圖譜標示的相關禁忌疾病**（非仿單內容）：腎臟疾病（含慢性腎衰竭、末期腎病）、高鈣血症與相關疾病（副甲狀腺機能亢進、類肉瘤病、腎鈣質沉著症）、腎結石、心臟與心血管疾病、高磷血症、苯酮尿症及苯丙胺酸代謝異常、地高辛中毒、心室顫動、便秘等。

其餘警語與禁忌症資料不足，詳細安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高（0.9985），但僅來自模型，無任何與甘胺酸相關的臨床試驗或文獻，證據等級為 L5。
- 缺乏作用機轉資料，也無仿單安全性資料，無法驗證生物學合理性。

**若要推進需要：**
- 補充甘胺酸的作用機轉資料，確認與鼻腔疾病的可能機轉連結
- 取得香港衛生署仿單的警語與禁忌症資料
- 確認可用給藥途徑（現有許可證多為注射或沖洗劑型，並無鼻腔製劑）
- 進行針對甘胺酸與鼻腔疾病的文獻與前臨床證據檢索
- 釐清「鼻腔疾病」的具體病症範圍，以界定可行的研究方向

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「共 20 張有效許可證（皆為單方），以上僅列出 5 張。」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 40 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

