---
layout: default
title: Evocalcet
parent: 僅模型預測 (L5)
nav_order: 358
evidence_level: L5
indication_count: 8
monitor_inn: "EVOCALCET"
predicted_indications: ["hyperphosphatemia (disease)", "tumoral calcinosis, hyperphosphatemic, familial", "familial hyperphosphatemic tumoral calcinosis/hyperphosphatemic hyperostosis syndrome", "pancreatitis", "hereditary hypercarotenemia and vitamin A deficiency", "primary hyperoxaluria", "familial apolipoprotein C-II deficiency", "C1 inhibitor deficiency"]
last_modified_at: 2026-11-24
description: "Evocalcet：預測新適應症為高磷血症 (Hyperphosphatemia)（證據等級 L5）。原適應症：副甲狀腺機能亢進"
---

# Evocalcet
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

## Evocalcet：從副甲狀腺機能亢進到高磷血症
{: .text-alpha }

## 一句話總結

Evocalcet 是一種鈣敏感受體（CaSR）調節劑（擬鈣劑），知識圖譜中記錄的原適應症為副甲狀腺機能亢進。
TxGNN 模型預測它可能對**高磷血症 (Hyperphosphatemia)** 有效，
但目前**沒有臨床試驗**，僅有 **2 篇文獻**（1 篇前臨床研究、1 篇與主題關聯有限的病例報告），且都未直接研究此疾病，證據仍屬模型預測層級。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 副甲狀腺機能亢進（知識圖譜記錄的關係；香港許可證未載明適應症文字） |
| 預測新適應症 | 高磷血症 (Hyperphosphatemia) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

目前缺乏經正式資料庫確認的詳細作用機轉資料。根據藥理資料，Evocalcet 是變構型擬鈣劑，作用於副甲狀腺細胞上的鈣敏感受體（CASR），抑制副甲狀腺素（PTH）分泌。

PTH 下降可減少骨吸收及鈣、磷的釋放，因此血磷理論上可能間接下降。前臨床研究（PMID 29614098）描述了 Evocalcet 抑制副甲狀腺細胞功能，且對腸胃道影響較小。不過，這只是慢性腎臟病繼發性副甲狀腺機能亢進情境下可能的次要效應，**並非直接降磷療效的證據**。

此外，此預測的證據中，沒有任何一項研究直接以高磷血症為對象，因此依規則證據等級只能判定為 L5。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [29614098](https://pubmed.ncbi.nlm.nih.gov/29614098/) | 2018 | 前臨床研究 | PloS one | 新型擬鈣劑 Evocalcet 可抑制副甲狀腺細胞功能，對腸胃道及 CYP 酵素影響小 |
| [40471524](https://pubmed.ncbi.nlm.nih.gov/40471524/) | 2025 | 病例報告 | Clinical journal of gastroenterology | 先天性肝纖維化合併繼發性副甲狀腺機能亢進患者出現快速進展的瀰漫性肝鈣化；不足以證實療效 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68425 | ORKEDIA TABLETS 2MG | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-68424 | ORKEDIA TABLETS 1MG | 單一成分 | DKSH HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-evocalcet-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Evocalcet 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | evocalcet | 2 |
| 註冊證持有商 | DKSH HONG KONG LIMITED | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-evocalcet-1 -->

## 安全性考量

- **藥物交互作用**：藥理資料僅顯示其作用標的為 CASR（鈣敏感受體），未列出具體藥物間交互作用。

其餘安全性資訊（警語、禁忌症）請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 高磷血症預測僅有模型分數與間接的機轉推論，沒有臨床試驗，也沒有直接研究此疾病的文獻。
- 擬鈣劑透過降低 PTH 對血磷的影響是間接的，尚未有 Evocalcet 直接降磷的證據。

**若要推進需要：**
- 取得 Evocalcet 在透析或慢性腎臟病患者血磷變化的臨床資料（如既有繼發性副甲狀腺機能亢進試驗的血磷次要指標）。
- 補充作用機轉資料及香港仿單的警語、禁忌症與核准適應症。
- 評估是否需要設計以血磷為主要終點的前瞻性研究。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

