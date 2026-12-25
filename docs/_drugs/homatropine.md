---
layout: default
title: Homatropine
parent: 僅模型預測 (L5)
nav_order: 439
drugbank_id: DB11181
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Homatropine"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "gastroduodenitis", "overactive bladder (disease)"]
description: "Homatropine：預測新適應症為馬尾症候群 (cauda equina syndrome)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Homatropine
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

## Homatropine: 馬尾症候群 (cauda equina syndrome)
{: .text-alpha }

## 一句話總結

Homatropine 是一種抗膽鹼（毒蕈鹼拮抗）藥物，原本用於消化性潰瘍、葡萄膜炎、睫狀肌麻痺等疾病。
TxGNN 模型預測它可能對**馬尾症候群 (Cauda Equina Syndrome)** 有效，
但目前**沒有任何臨床試驗或文獻**支持，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 馬尾症候群 (cauda equina syndrome) |
| TxGNN 預測分數 | 0.9989 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。根據已知資訊，Homatropine 屬於毒蕈鹼拮抗劑（抗膽鹼藥物）類別，這類藥物能降低逼尿肌收縮力，理論上可能改善馬尾症候群繼發的膀胱功能障礙。

但需要注意：馬尾症候群的本質是需要緊急手術處理的神經壓迫，抗膽鹼藥物最多只能緩解下游的泌尿症狀，無法治療疾病本身。此預測完全依賴模型分數，缺乏任何實證支持。

模型另外預測了三個適應症，同樣僅有 L5 證據：

| 排名 | 預測適應症 | 預測分數 | 說明 |
|------|-----------|---------|------|
| 2 | 神經性膀胱（本體論中已標為過時術語） | 0.9975 | 抗毒蕈鹼藥物用於神經性逼尿肌過動有類別層級的依據；需先對應到現行術語（如 neurogenic detrusor overactivity）再評估 |
| 3 | 胃十二指腸炎 | 0.9951 | 與既有的消化性潰瘍適應症最接近，但抗膽鹼藥物已非標準治療 |
| 4 | 膀胱過動症 | 0.9916 | 類別層級理由強，但已有更具膀胱選擇性且研究較充分的藥物，且抗膽鹼副作用需評估 |

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66532 | HOMATROPINE HBR EYE DROPS 2% W/V | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |

<!-- licenses:end -->

此許可證為單一成分製劑（狀態見上表），製造商為 JEAN-MARIE PHARMACAL CO LTD。許可證品名所示劑型為眼用製劑，與預測的新適應症（泌尿或神經相關）給藥途徑不同，若要推進需評估劑型與途徑的相容性。

<!-- review:begin hk-lic-20261201s-homatropine-1 -->

> **查核更正（2026-12-01）**：原文為「此為香港唯一的許可證（單一成分、有效），製造商為 JEAN-MARIE PHARMACAL CO LTD。目前上市的劑型為眼用製劑，」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-homatropine-1 -->

<!-- review:begin hk-lf-20261225-homatropine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Homatropine 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | homatropine hydrobromide | 1 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-homatropine-1 -->

## 安全性考量

- **禁忌症（來自知識圖譜，非仿單內容）**：知識圖譜列出的相關疾病包括高血壓、低血壓、肝衰竭、肝性腦病變、癲癇、胃潰瘍、焦慮症、卟啉症、腎臟疾病、膽囊疾病、血小板低下、嗜中性球低下、顆粒球缺乏症、甲狀腺功能低下、發炎性腸道疾病、良性前列腺增生、冠狀動脈疾病、阻塞性睡眠呼吸中止症、物質濫用或依賴等。
- **藥物交互作用**：共 17 筆紀錄，其中：
  - **重大 (Major)**：氯化鉀 (Potassium chloride)、檸檬酸鉀 (Potassium citrate)
  - **中度 (Moderate)**：其他抗膽鹼藥物（Dicyclomine、Glycopyrronium、Hyoscyamine、Mepenzolate、Methscopolamine、Propantheline、Ipratropium）、鴉片類（Opium、Hydrocodone）、膽鹼酯酶抑制劑（Edrophonium、Physostigmine），以及 Cyclizine、Phenindamine、Phenylephrine、Thiethylperazine 等

仿單的警語與禁忌資料尚未取得，詳細資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 四項預測皆僅有模型分數支持（L5），沒有任何臨床試驗或文獻。
- 馬尾症候群的核心問題是神經壓迫，抗膽鹼藥物無法治療疾病本身；香港現有劑型也是眼用製劑，與預測用途不符。

**若要推進需要：**
- 取得香港仿單的警語與禁忌資料，完成安全性篩選
- 補充作用機轉（MOA）資料
- 將「神經性膀胱」對應到現行本體論術語後重新評估
- 針對 Homatropine 本身進行文獻與臨床試驗檢索
- 評估是否需要全身性或其他劑型，並與已有充分證據的膀胱選擇性抗毒蕈鹼藥物比較
- 若仍想探索，優先考慮與既有適應症最接近的胃十二指腸炎，或以膀胱症狀為目標的方向，而非馬尾症候群本身

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「唯一許可證（有效）…目前上市的劑型」→「狀態見上表…品名所示劑型」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

