---
layout: default
title: Orphenadrine
parent: 僅模型預測 (L5)
nav_order: 647
drugbank_id: DB01173
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Orphenadrine"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "congenital disorder of glycosylation with defective fucosylation", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "schizophrenia", "myopia X-linked", "myopia 26, X-linked, female-limited"]
description: "Orphenadrine：預測新適應症為Retinal dystrophy with or without extraocular anomalies（證據等級 L5）。香港藥劑製品註冊：22 張（有效 22 張）"
---

# Orphenadrine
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

## Orphenadrine: Retinal dystrophy with or without extraocular anomalies
{: .text-alpha }

## 一句話總結

Orphenadrine 是一種抗膽鹼藥物，原本用於帕金森氏症 (Parkinson disease) 及相關帕金森症候群。
TxGNN 模型預測它可能對**思覺失調症 (Schizophrenia)** 有效，
目前**無臨床試驗登記**，僅有 **17 篇文獻**，且多為輔助處理抗精神病藥物副作用的研究，並非直接證明抗精神病療效。

> 說明：TxGNN 預測分數最高的是視網膜失養症，但該項完全沒有試驗或文獻支持。本報告選擇有文獻證據的思覺失調症作為主要評估對象。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Retinal dystrophy with or without extraocular anomalies |
| TxGNN 預測分數 | 0.9929 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 22 張／共 22 張） |
| 許可證數 | 22 張（有效 22 張） |
| 建議決策 | Hold（列為研究問題，暫不推進） |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Orphenadrine 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「其作用模式尚未明確確立，但可能與止痛特性有關。Orphenadrine citrate具有抗膽鹼作用。」英文原文："The mode of action has not been clearly identified but may be related to analgesic properties. Orphenadrine citrate possesses anticholinergic actions."（[DailyMed: orphenadrine citrate prescribing information, Actavis Pharma, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aec8ad3a-f717-4e74-b7b9-19debdaad79a)，版本日期 2016-07-20；查閱日期 2026-11-19）。根據已知資訊，Orphenadrine 是抗膽鹼（抗毒蕈鹼）藥物，同時具有抗組織胺及 NMDA 受體通道阻斷的活性。其在帕金森氏症的療效來自於阻斷膽鹼作用以改善動作症狀。

在臨床上，Orphenadrine 長期與抗精神病藥（如 haloperidol）併用，用來處理藥物引起的錐體外症候群。因此它與思覺失調症的關聯，主要是「處理治療副作用」，而不是治療疾病本身。

NMDA 通道阻斷作用與思覺失調症的麩胺酸假說有理論上的連結，但目前只有前臨床研究（大鼠聽覺驚嚇的前脈衝抑制實驗）。此外，抗膽鹼藥物可能加重遲發性運動不良與認知功能損害，這是需要留意的風險。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

以下依研究類型排序，部分文獻的研究設計僅依標題暫定分類。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [29341071](https://pubmed.ncbi.nlm.nih.gov/29341071/) | 2018 | Review | Cochrane Database Syst Rev | 抗膽鹼藥物用於抗精神病藥引起的遲發性運動不良 |
| [10796321](https://pubmed.ncbi.nlm.nih.gov/10796321/) | 2000 | Review | Cochrane Database Syst Rev | 抗膽鹼藥物用於神經抑制劑引起的遲發性運動不良 |
| [3698889](https://pubmed.ncbi.nlm.nih.gov/3698889/) | 1986 | 臨床研究 | L'Encephale | 22 名患者；Orphenadrine 顯著減少 haloperidol 引起的錐體外症狀，停藥後明顯惡化 |
| [8369232](https://pubmed.ncbi.nlm.nih.gov/8369232/) | 1993 | 臨床研究（安慰劑對照） | Schizophr Res | 比較安慰劑、Orphenadrine 與遞增劑量 chlorpromazine 對慢性思覺失調症注意力作業的影響 |
| [324238](https://pubmed.ncbi.nlm.nih.gov/324238/) | 1977 | 臨床研究 | Acta Psychiatr Scand | 118 名長期服用抗精神病藥者，評估是否需要抗帕金森藥 |
| [4571143](https://pubmed.ncbi.nlm.nih.gov/4571143/) | 1972 | 臨床比較（安慰劑對照） | Psychol Med | 比較 amantadine、Orphenadrine 與安慰劑對吩噻嗪引起帕金森症的控制 |
| [2616635](https://pubmed.ncbi.nlm.nih.gov/2616635/) | 1989 | 自然觀察研究 | Pharmacopsychiatry | 44 名門診患者，haloperidol 合併 Orphenadrine 後的殘餘帕金森症狀 |
| [3962752](https://pubmed.ncbi.nlm.nih.gov/3962752/) | 1986 | 臨床研究 | Acta Neurol | Orphenadrine 血漿濃度與錐體外副作用改善的關係 |
| [12459931](https://pubmed.ncbi.nlm.nih.gov/12459931/) | 2003 | 前臨床 | Psychopharmacology | NMDA 通道阻斷劑對大鼠前脈衝抑制的影響 |
| [19524386](https://pubmed.ncbi.nlm.nih.gov/19524386/) | 2009 | 分析方法 | J Pharm Biomed Anal | 建立思覺失調症患者血漿 Orphenadrine 濃度的 HPLC 檢測法 |

另有數篇 1959–1965 年的歷史報告（如 reserpine 合併 Orphenadrine 的高劑量治療），因年代久遠且多無摘要，未列入。

---

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出部分許可證。資料中未提供劑型與核准適應症。

<!-- review:begin hk-lic-20261117-orphenadrine-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 20 張有效許可證（皆為單方），以下列出 5 張。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-orphenadrine-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-46326 | TENSIONLEX TAB 100MG | 單一成分 | YAT SENG TRADING CO | 有效 |
| HK-65487 | MANGA TABLETS | 複方 | R. MANSTIEN (AUSTRALIA) LIMITED | 有效 |
| HK-55766 | MYOFLEX TAB | 複方 | LEAMYK INVESTMENT LIMITED | 有效 |
| HK-62231 | JMP PARACETAMOL & ORPHENADRINE CITRATE TABLETS | 複方 | SYNCO (H.K.) LIMITED | 有效 |
| HK-19321 | NORGESIC TAB | 複方 | INOVA PHARMACEUTICALS (HONG KONG) LIMITED | 有效 |

上表列出其中 5 張（共 22 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-orphenadrine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Orphenadrine 在資料中有 22 項註冊，其中 22 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | orphenadrine citrate; paracetamol | 21 |
| 有效成分組合（註冊名單原文） | orphenadrine citrate | 1 |
| 註冊證持有商 | SYNCO (H.K.) LIMITED | 5 |
| 註冊證持有商 | WAI LUN TRADING CO | 2 |
| 註冊證持有商 | VAST RESOURCES PHARMACEUTICAL LTD | 2 |
| 註冊證持有商 | YUNG SHIN CO LTD | 2 |
| 註冊證持有商 | YAT SENG TRADING CO | 1 |
| 註冊證持有商 | 其餘 10 項 | 10 |
| 製劑類別 | 複方 | 21 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 22 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-orphenadrine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自 TxGNN 知識圖譜，非仿單內容）：青光眼、良性攝護腺肥大、膀胱頸阻塞、幽門狹窄、重症肌無力、賁門弛緩症、癲癇、肝腎功能不全、心臟傳導疾病、消化性潰瘍、血小板減少、貧血等。
- **藥物交互作用**（共查得 100 筆，以下為主要者）：
  - 嚴重 (Major)：Morphine（含脂質體劑型）、Potassium citrate、Potassium chloride
  - 中度 (Moderate)：Hyoscyamine、Atropine、Glycopyrronium、Dicyclomine、Loperamide、Bupropion、Metoclopramide 等多種抗膽鹼或腸胃道藥物

其他警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 思覺失調症方面僅有以副作用管理為主的文獻，沒有臨床試驗，也沒有證據顯示 Orphenadrine 本身具抗精神病療效。
- 抗膽鹼藥可能加重遲發性運動不良與認知問題，風險與效益尚不明確。

**若要推進需要：**
- 補齊詳細的作用機轉資料（MOA）。
- 取得香港衛生署仿單的警語與禁忌資料。
- 設計針對 NMDA 阻斷作用與思覺失調症症狀（而非錐體外副作用）的前瞻性研究。
- 評估對認知功能與遲發性運動不良的長期影響。
- 其他預測適應症（視網膜失養症、糖基化先天異常、X 連鎖近視、CMT1G 等）完全沒有證據，且機轉上缺乏關聯，不建議優先投入。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 20 張有效許可證（皆為單方），以下列出 5 張。」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: orphenadrine citrate prescribing information, Actavis Pharma, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aec8ad3a-f717-4e74-b7b9-19debdaad79a) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 22 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

