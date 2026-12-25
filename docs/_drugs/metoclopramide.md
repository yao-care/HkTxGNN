---
layout: default
title: Metoclopramide
parent: 僅模型預測 (L5)
nav_order: 577
drugbank_id: DB01233
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "METOCLOPRAMIDE"
predicted_indications: ["gastroduodenitis", "peptic ulcer perforation"]
description: "Metoclopramide：預測新適應症為Gastroduodenitis（證據等級 L5）。香港藥劑製品註冊：19 張（有效 17 張）"
---

# Metoclopramide
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Metoclopramide: Gastroduodenitis
{: .text-alpha }

## 一句話總結

Metoclopramide（胃復能）是一種促進腸胃蠕動的藥物，原本用於胃食道逆流疾病與食道炎。
TxGNN 模型預測它可能對**胃潰瘍 (Gastric Ulcer)** 有效，目前有 **1 個臨床試驗**和 **20 篇文獻**與此方向相關，但證據多屬間接，且試驗探討的是內視鏡前的程序性用途，並非潰瘍治療。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Gastroduodenitis |
| TxGNN 預測分數 | 0.9990 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 17 張／共 19 張） |
| 許可證數 | 19 張（有效 17 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Metoclopramide 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Metoclopramide可刺激上消化道的蠕動，而不刺激胃、膽汁或胰臟的分泌。Metoclopramide治療胃食道逆流及急性與復發性糖尿病胃輕癱的確切作用機轉尚未完全確立。」英文原文："Metoclopramide stimulates motility of the upper gastrointestinal tract without stimulating gastric, biliary, or pancreatic secretions. The exact mechanism of action of metoclopramide in the treatment of gastroesophageal reflux and acute and recurrent diabetic gastroparesis has not been fully established."（[DailyMed: Reglan (metoclopramide hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de55c133-eb08-4a35-91a2-5dc093027397)，版本日期 2026-02-09；查閱日期 2026-11-19）。依文獻整理，Metoclopramide 是多巴胺 D2 受體拮抗劑與 5-HT4 受體促效劑，可增強胃排空與上消化道蠕動。

這與原適應症（胃食道逆流）有明確關聯，因為促進胃排空和提升食道下括約肌張力有助於減少逆流。對胃潰瘍而言，它可能改善潰瘍伴隨的消化不良、胃排空延遲及鹼性（膽汁）逆流等症狀。

但必須說明，Metoclopramide 沒有已知的抑制胃酸、清除幽門螺旋桿菌或保護黏膜的作用。因此即使有益，也僅是症狀性或程序性的幫助，不會直接促進潰瘍癒合。

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT05746377](https://clinicaltrials.gov/study/NCT05746377) | Phase 4 | 未知 | 60 | 上消化道出血患者於內視鏡前給予 Metoclopramide，評估能否減少重複內視鏡/介入/手術並改善胃壁視野（程序性用途，非潰瘍治療） |

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [42259699](https://pubmed.ncbi.nlm.nih.gov/42259699/) | 2026 | RCT | Rev Gastroenterol Mex | 高劑量 Metoclopramide 對比安慰劑，評估急性上消化道出血的內視鏡視野（程序性用途；結果未取得） |
| [38059896](https://pubmed.ncbi.nlm.nih.gov/38059896/) | 2024 | RCT | Am J Gastroenterol | 評估靜脈注射 Metoclopramide 對活動性上消化道出血內視鏡胃部視野的效果 |
| [786607](https://pubmed.ncbi.nlm.nih.gov/786607/) | 1976 | Review | Drugs | 藥理與臨床用途回顧，涵蓋上消化道出血的緊急內視鏡輔助 |
| [19445547](https://pubmed.ncbi.nlm.nih.gov/19445547/) | 2009 | 系統性回顧 | Paediatr Drugs | 兒童胃食道逆流的藥物治療證據回顧 |
| [12825960](https://pubmed.ncbi.nlm.nih.gov/12825960/) | 2003 | Review | Drugs | 糖尿病胃輕癱的概念與治療選項 |
| [11879596](https://pubmed.ncbi.nlm.nih.gov/11879596/) | 2002 | Review | Curr Treat Options Gastroenterol | 功能性（非潰瘍性）消化不良的診斷與治療 |
| [8095331](https://pubmed.ncbi.nlm.nih.gov/8095331/) | 1993 | Review | Postgrad Med | 對標準療法無反應的難治性潰瘍與逆流性食道炎之策略 |
| [2730234](https://pubmed.ncbi.nlm.nih.gov/2730234/) | 1989 | 動物實驗 | Arch Int Pharmacodyn Ther | 大鼠模型中 Metoclopramide 顯示潰瘍保護與抗分泌作用（前臨床） |
| [6782467](https://pubmed.ncbi.nlm.nih.gov/6782467/) | 1981 | 雙盲交叉研究 | MMW Munch Med Wochenschr | 健康受試者中 Metoclopramide 不顯著改變血清胃泌素與胃酸分泌 |
| [8686797](https://pubmed.ncbi.nlm.nih.gov/8686797/) | 1996 | Review | Am J Surg | 胃手術後胃排空延遲（多因消化性潰瘍手術）及促動力藥角色 |

---

## 香港上市資訊

香港含本藥成分的許可證皆為單方（HK-47468、HK-47467 已註銷；張數見本頁快速總覽與「香港上市資訊」的許可證表），以下列出 5 張主要許可證（資料中未載明劑型與核准適應症文字）：

<!-- review:begin hk-lic-20261117-metoclopramide-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 19 張有效的單方許可證，」。已更正：HK-47468、HK-47467 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-metoclopramide-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-29060 | SYNTOMIDE TAB 10MG | 單一成分 | SYNCO (H.K.) LIMITED | 有效 |
| HK-07173 | PRIMPERAN INJ 10MG/2ML | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-64279 | CLOPERAN 10 TABLETS 10MG | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |
| HK-36811 | METOCLOPRAMIDE TAB 10MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-37155 | SYNTOMIDE SYRUP 5MG/5ML | 單一成分 | SYNCO (H.K.) LIMITED | 有效 |

上表列出其中 5 張（共 19 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-metoclopramide-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Metoclopramide 在資料中有 19 項註冊，其中 17 項仍在現行名單，2 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | metoclopramide hydrochloride | 16 |
| 有效成分組合（註冊名單原文） | metoclopramide (as hydrochloride) | 1 |
| 註冊證持有商 | SYNCO (H.K.) LIMITED | 3 |
| 註冊證持有商 | HEALTHCARE PHARMASCIENCE LIMITED | 2 |
| 註冊證持有商 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 2 |
| 註冊證持有商 | SWISS PHARMACEUTICAL (HK) COMPANY LIMITED | 2 |
| 註冊證持有商 | SANOFI HONG KONG LIMITED | 1 |
| 註冊證持有商 | 其餘 7 項 | 7 |
| 製劑類別 | 單一成分 | 17 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 17 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-metoclopramide-1 -->

## 安全性考量

**禁忌症（來自知識圖譜的藥物—疾病禁忌關聯，非仿單文字）：**
- 神經系統：癲癇、帕金森氏症及類帕金森疾患、遲發性運動障礙、扭轉性肌張力不全、抗精神病藥惡性症候群
- 腫瘤/內分泌：嗜鉻細胞瘤、副神經節瘤
- 心血管/代謝：高血壓、紫質症
- 其他：肝硬化、腎功能不全、活動性消化性潰瘍、焦慮及神經症類疾患

**藥物交互作用：**
查詢共 100 筆，以下為部分重點：
- **重大 (Major)**：Tramadol、Amisulpride
- **中度 (Moderate)**：Fentanyl、Codeine、Dihydrocodeine、Alprazolam、Amitriptyline、Amantadine、乙醇、Cetirizine 等（多為中樞抑制或錐體外症狀風險疊加）

原廠仿單的警語與禁忌尚未取得，請另行參考仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 唯一的臨床試驗是內視鏡前的程序性輔助（Phase 4、60 人、狀態未知），並非潰瘍治療；其餘多為一般性回顧與動物研究，機轉上也無潰瘍癒合作用。
- 知識圖譜顯示活動性消化性潰瘍為禁忌關聯，且仿單安全性資料尚缺，目前不宜推進。

**若要推進需要：**
- 取得香港原廠仿單的警語與禁忌資料，並釐清「活動性消化性潰瘍」禁忌的依據
- 補充 DrugBank 的作用機轉資料
- 取得 2026 年高劑量 Metoclopramide RCT（PMID 42259699）及 2024 年 RCT（PMID 38059896）的完整結果
- 釐清擬定位為症狀治療（消化不良、胃排空延遲）或程序性輔助（內視鏡前準備），並據此設計臨床問題與終點

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 19 張有效的單方許可證，」→「香港含本藥成分的許可證皆為單方（HK-47468、HK-47」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Reglan (metoclopramide hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de55c133-eb08-4a35-91a2-5dc093027397) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 17 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

