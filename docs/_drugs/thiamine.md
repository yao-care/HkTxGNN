---
layout: default
title: Thiamine
parent: 僅模型預測 (L5)
nav_order: 872
drugbank_id: DB00152
evidence_level: L5
indication_count: 3
monitor_inn: "THIAMINE"
predicted_indications: ["resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "primary hereditary glaucoma", "open-angle glaucoma"]
last_modified_at: 2026-11-24
description: "Thiamine：預測新適應症為甲狀腺素受體 β 突變引起的甲狀腺素抗性症候群（證據等級 L5）。原適應症：本次資料未載明"
---

# Thiamine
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

## Thiamine：甲狀腺素受體 β 突變引起的甲狀腺素抗性症候群（TxGNN 預測，證據薄弱）
{: .text-alpha }

> 說明：本報告的主要預測為排名第 1 的「甲狀腺荷爾蒙受體 β 突變所致的甲狀腺荷爾蒙抗性」。另附排名第 2、第 3 的預測，因其中「開角型青光眼」有少量間接文獻。

## 一句話總結

Thiamine（維生素 B1）是碳水化合物代謝酵素的輔因子，在香港有多張單一成分許可證，但本次資料中沒有登載核准適應症文字。
TxGNN 模型預測它可能對**甲狀腺荷爾蒙抗性（THRB 突變）**、**原發性遺傳性青光眼**及**開角型青光眼**有效，但前兩者沒有任何臨床試驗或文獻，第三者僅有間接的觀察性文獻，**沒有任何直接研究該疾病治療效果的臨床試驗**。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本次資料未載明（許可證資料中核准適應症欄位皆為空白） |
| 預測新適應症 | 甲狀腺荷爾蒙受體 β 突變所致的甲狀腺荷爾蒙抗性 |
| TxGNN 預測分數 | 0.9943 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 114 張／共 118 張） |
| 許可證數 | 118 張（有效 114 張） |
| 建議決策 | Hold |

**其他預測適應症：**

| 預測適應症 | TxGNN 分數 | 證據等級 | 建議 |
|-----------|-----------|---------|------|
| 原發性遺傳性青光眼 | 0.9940 | L5 | Hold |
| 開角型青光眼 | 0.9936 | L5（見下方說明） | Hold（僅作為研究問題） |

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。已知 Thiamine 是碳水化合物代謝酵素（如丙酮酸脫氫酶、轉酮酶）的輔因子，在能量代謝中扮演角色。

**甲狀腺荷爾蒙抗性：** 這類疾病由甲狀腺荷爾蒙受體 β（THRB）突變造成，目前資料中看不出 Thiamine 與此機轉有任何合理連結。這是純計算模型的預測，沒有試驗或文獻支持，分數雖高但可信度低。

**遺傳性青光眼：** 此類疾病主要由房水排出或發育相關的基因缺陷（如 MYOC、CYP1B1）所致。有人推測粒線體與代謝支持可能保護視網膜神經節細胞，但這只是推測，並無資料證實。

**開角型青光眼：** 粒線體功能異常與氧化壓力被認為與視網膜神經節細胞流失有關，Thiamine 支持粒線體能量代謝，因此存在理論上的間接關聯。但目前只有觀察性資料，無法推論因果。

## 臨床試驗證據

目前無相關臨床試驗登記。（三項預測適應症皆無。）

## 文獻證據

以下文獻皆針對開角型青光眼（排名第 3 的預測）。甲狀腺荷爾蒙抗性與遺傳性青光眼目前無相關文獻。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [485004](https://pubmed.ncbi.nlm.nih.gov/485004/) | 1979 | 觀察性（病例對照／生化關聯） | Annals of Ophthalmology | 38 名青光眼患者與 12 名對照比較，患者血中 Thiamine 濃度顯著較低（P<0.001），維生素 C 無顯著差異；提示青光眼患者可能有 Thiamine 吸收不良 |
| [32214001](https://pubmed.ncbi.nlm.nih.gov/32214001/) | 2020 | 橫斷面（族群調查） | Nutrients | 以韓國國家健康營養調查分析營養攝取與原發性開角型青光眼的關聯 |
| [29565276](https://pubmed.ncbi.nlm.nih.gov/29565276/) | 2018 | 橫斷面（族群調查） | Nutrients | 分析飲食菸鹼酸與開角型青光眼的關聯（非 Thiamine 專屬研究） |
| [40402521](https://pubmed.ncbi.nlm.nih.gov/40402521/) | 2025 | 代謝體學（實驗室／觀察性） | Investigative Ophthalmology & Visual Science | 分析青光眼患者房水代謝物，並在小鼠中評估關鍵代謝物的抗發炎與神經保護潛力 |
| [30025119](https://pubmed.ncbi.nlm.nih.gov/30025119/) | 2018 | 分子剖析（觀察性） | Investigative Ophthalmology & Visual Science | 以次世代定序分析不同程度視神經病變青光眼眼睛的 microRNA 表現 |
| [41889963](https://pubmed.ncbi.nlm.nih.gov/41889963/) | 2026 | 基礎機轉研究（預印本） | bioRxiv | 探討 MIF-CD74 訊號在小樑網功能異常中的角色 |

**證據等級說明：** 以上文獻多屬關聯性或基礎研究，僅 1979 年研究直接測量 Thiamine，且為相關性觀察，並非介入試驗。由於沒有任何臨床試驗或文獻直接研究 Thiamine 治療這些疾病的效果，依規則三項預測皆以 **L5** 判定。

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。核准適應症文字與劑型在資料中皆為空白。以下列出 5 張主要許可證：

<!-- review:begin hk-lic-20261117-thiamine-1 -->

> **查核更正（2026-11-24）**：原文為「本次資料列出 20 張單一成分許可證（至少 20 張，清單可能不完整），皆為有效狀態。」。已更正：HK-48375、HK-48431、HK-48433、HK-48432 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-thiamine-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-11285 | VITAMIN B-1 TAB 100MG | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-08077 | THIAMINE CHLORIDE TAB 50MG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-43809 | SUPER-B1 TAB 50MG | 單一成分 | CHRISTO PHARM LTD | 有效 |
| HK-26261 | NEO-ACTIVE VITAMIN B1 TAB 100MG | 單一成分 | CHRISTO PHARM LTD | 有效 |
| HK-62703 | THIAMIJECT INJECTION 1000MG/10ML | 單一成分 | SINO-ASIA PHARMACEUTICAL SUPPLIES LTD | 有效 |

上表列出其中 5 張（共 118 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-thiamine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Thiamine 在資料中有 118 項註冊，其中 114 項仍在現行名單，4 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | bromhexine hydrochloride; caffeine; chlorphenamine maleate; lysozyme hydrochloride; paracetamol; pentoxyverine citrate; phenylephrine hydrochloride; salicylamide; thiamine hydrochloride | 29 |
| 有效成分組合（註冊名單原文） | cyanocobalamin; indomethacin; magnesium trisilicate; pyridoxine hydrochloride; thiamine hydrochloride | 26 |
| 有效成分組合（註冊名單原文） | betamethasone; dexchlorpheniramine maleate; phenylephrine hydrochloride; thiamine hydrochloride | 7 |
| 有效成分組合（註冊名單原文） | bromhexine hydrochloride; brompheniramine maleate; caffeine; paracetamol; pentoxyverine citrate; phenylephrine hydrochloride; thiamine hydrochloride | 7 |
| 有效成分組合（註冊名單原文） | chlorphenamine maleate; paracetamol; phenylephrine hydrochloride; thiamine hydrochloride | 5 |
| 有效成分組合（註冊名單原文） | thiamine hydrochloride | 4 |
| 有效成分組合（註冊名單原文） | 其餘 24 項 | 36 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 44 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 27 |
| 註冊證持有商 | MEYER PHARMACEUTICALS LTD | 14 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 5 |
| 註冊證持有商 | CHRISTO PHARM LTD | 4 |
| 註冊證持有商 | 其餘 15 項 | 20 |
| 製劑類別 | 複方 | 109 |
| 製劑類別 | 單一成分 | 5 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 114 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-thiamine-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 三項預測的 TxGNN 分數雖高（0.9940 左右），但皆無臨床試驗，也沒有直接研究 Thiamine 治療這些疾病的文獻，證據等級為 L5。
- 甲狀腺荷爾蒙抗性與遺傳性青光眼找不到機轉連結；開角型青光眼僅有間接的觀察性訊號，最多可作為後續的研究問題。

**若要推進需要：**
- 取得 Thiamine 的作用機轉資料，並補齊香港許可證的核准適應症與仿單警語、禁忌症
- 若有意探討開角型青光眼，先進行系統性文獻回顧，並以前臨床或小型探索性研究驗證 Thiamine 的神經保護假說
- 確認各預測疾病的目標劑量與給藥途徑是否與現有劑型相容
- 不建議在缺乏上述證據前針對甲狀腺荷爾蒙抗性或遺傳性青光眼投入資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「本次資料列出 20 張單一成分許可證（至少 20 張，清單可能不完整），皆為有效」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 114 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

