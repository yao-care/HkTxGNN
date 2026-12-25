---
layout: default
title: Felbinac
parent: 僅模型預測 (L5)
nav_order: 365
evidence_level: L5
indication_count: 9
monitor_inn: "FELBINAC"
predicted_indications: ["brachyolmia-amelogenesis imperfecta syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "myosclerosis", "brachyolmia", "pseudoachondroplasia", "rheumatoid nodulosis", "combined immunodeficiency due to moesin deficiency", "rheumatoid factor-positive polyarticular juvenile idiopathic arthritis", "juvenile idiopathic arthritis"]
last_modified_at: 2026-11-24
description: "Felbinac：預測新適應症為Brachyolmia-amelogenesis imperfecta syndrome（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Felbinac
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Felbinac: Brachyolmia-amelogenesis imperfecta syndrome
{: .text-alpha }

## 一句話總結

Felbinac 是一種外用非類固醇消炎止痛藥（NSAID），知識圖譜中記錄的相關適應症為骨關節炎與關節病變。
TxGNN 模型預測它可能對**腦骨發育不全-牙釉質發育不全症候群 (brachyolmia-amelogenesis imperfect syndrome)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Brachyolmia-amelogenesis imperfecta syndrome |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。Felbinac 屬於芳基乙酸類 NSAID，一般認為透過抑制環氧合酶（COX）減少前列腺素生成，以緩解發炎與疼痛。

本預測的疾病是一種罕見的遺傳性骨骼與牙齒疾病（與 LTBP3 變異相關）。COX 抑制並不針對其根本的遺傳缺陷，因此機轉上找不到合理連結。較可能的解釋是：模型因為此疾病與骨關節炎同屬肌肉骨骼相關網絡而給出高分，而非真有治療機轉。

其他同類預測也有相同問題，例如髖肢中段發育不良（Hunter-Thompson 型）、肌硬化症、脊柱短軀症、假性軟骨發育不全等，皆缺乏證據。其中機轉上較合理的是**青少年特發性關節炎（JIA）**：NSAID 是 JIA 症狀治療的一環，但 felbinac 用於 JIA 沒有任何試驗或文獻，兒童安全性與療效也未驗證，只能視為研究問題。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-56207 | SUPER STRONG AMMELTZ FELBINA-ACE LIQUID | 複方 | KOBAYASHI PHARMACEUTICAL (HONG KONG) COMPANY LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-felbinac-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Felbinac 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | felbinac; menthol | 1 |
| 註冊證持有商 | KOBAYASHI PHARMACEUTICAL (HONG KONG) COMPANY LIMITED | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-felbinac-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 所預測的疾病沒有任何臨床試驗或文獻直接研究，證據等級為 L5，且機轉上缺乏合理連結。
- 作用機轉與安全性資料皆缺漏，無法進一步評估。

**若要推進需要：**
- 補齊 felbinac 的作用機轉資料
- 取得香港衛生署仿單中的警語、禁忌與適應症資訊
- 若要探索，建議優先評估青少年特發性關節炎（JIA）這個較合理的方向，先做文獻回顧與兒童安全性評估
- 對遺傳性骨骼發育不良類疾病，除非有新的機轉證據，否則不建議投入資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

