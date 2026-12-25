---
layout: default
title: Clobetasone
parent: 僅模型預測 (L5)
nav_order: 214
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Clobetasone：預測新適應症為原發性皮膚 T 細胞淋巴瘤 (primary cutaneous T-cell lymphoma)（證據等級 L5）。原適應症：香港許可證資料未載明"
monitor_inn: "Clobetasone"
predicted_indications: ["primary cutaneous T-cell lymphoma", "Sezary syndrome", "primary cutaneous B-cell lymphoma", "granulomatous slack skin disease", "Crohn's colitis", "adrenocortical insufficiency", "primary cutaneous T-cell non-Hodgkin lymphoma", "nephrotic syndrome", "cystic teratoma", "spinal cord dermoid cyst"]
---

# Clobetasone
{: .fs-9 }

證據等級: **L5** | 預測適應症: **10** 個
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

## Clobetasone：從皮膚炎症性疾病到原發性皮膚 T 細胞淋巴瘤
{: .text-alpha }

## 一句話總結

Clobetasone 是中效局部外用皮質類固醇（糖皮質素受體促效劑），香港的註冊張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表。
TxGNN 模型預測它可能對**原發性皮膚 T 細胞淋巴瘤 (primary cutaneous T-cell lymphoma)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持，僅屬模型預測（證據等級 L5）。

<!-- review:begin hk-lic-20261201s-clobetasone-1 -->

> **查核更正（2026-12-01）**：原文為「在香港已有 4 張有效許可證。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-clobetasone-1 -->

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料未載明 |
| 預測新適應症 | 原發性皮膚 T 細胞淋巴瘤 (primary cutaneous T-cell lymphoma) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold（列為研究問題，待補充證據） |

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。根據已知資訊，Clobetasone 屬於中效局部外用皮質類固醇，作用於糖皮質素受體，具有抗發炎及淋巴細胞抑制作用。

局部外用皮質類固醇在臨床上已用於早期斑塊／斑片型蕈樣肉芽腫（皮膚 T 細胞淋巴瘤的一種亞型）的皮膚導向治療，機轉與誘導淋巴細胞凋亡及抗發炎作用有關。因此就藥物類別而言，此預測有合理的生物學基礎。

需要注意的是，這是類別層級的推論，並無 clobetasone 專屬的試驗或文獻佐證。極高的 TxGNN 分數只代表模型預測，不等於臨床有效。

## 其他預測適應症

模型另外預測了下列適應症，皆為 L5，沒有試驗或文獻支持：

| 排名 | 預測適應症 | 分數 | 評估 |
|------|-----------|------|------|
| 2 | Sezary 症候群 | 0.9978 | 屬全身性白血病性疾病，中效外用藥不太可能改變病程，最多緩解皮膚症狀 |
| 3 | 原發性皮膚 B 細胞淋巴瘤 | 0.9977 | 僅有糖皮質素對淋巴細胞作用的一般性依據 |
| 4 | 肉芽腫性鬆弛皮膚病 | 0.9974 | 罕見的皮膚 T 細胞淋巴瘤變異型，罕見性使證據難以累積 |
| 5 | 克隆氏結腸炎 | 0.9972 | 外用皮膚藥物無腸道給藥用途，可能只是類別關聯 |
| 6 | 腎上腺皮質功能不全 | 0.9971 | 外用藥全身暴露低，不適合替代治療，方向存疑 |
| 7 | 原發性皮膚 T 細胞非何杰金氏淋巴瘤 | 0.9970 | 與原發性皮膚 T 細胞淋巴瘤基本屬同一疾病群 |
| 8 | 腎病症候群 | 0.9969 | 需全身性給藥，外用不太可能達到有效暴露 |
| 9 | 囊性畸胎瘤 | 0.9965 | 無合理機轉，此分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病間相似性，並非生物學證據 |
| 10 | 脊髓皮樣囊腫 | 0.9965 | 無合理機轉，此分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病間相似性，並非生物學證據 |

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-06945 | EUMOVATE CREAM 0.05% | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-51334 | U-CLOSONE CREAM 0.05% | 單一成分 | TAISHO PHARMACEUTICAL (HK) LTD | 有效 |
| HK-51335 | U-CLOSONE OINTMENT 0.05% | 單一成分 | TAISHO PHARMACEUTICAL (HK) LTD | 有效 |
| HK-56220 | PHARMANIAGA EUVADERM CREAM 0.05% W/W | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-clobetasone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Clobetasone 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | clobetasone butyrate | 4 |
| 註冊證持有商 | TAISHO PHARMACEUTICAL (HK) LTD | 2 |
| 註冊證持有商 | GLAXOSMITHKLINE LIMITED | 1 |
| 註冊證持有商 | HEALTHCARE PHARMASCIENCE LIMITED | 1 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-clobetasone-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

另外，局部外用皮質類固醇長期或大面積使用，可能造成下丘腦－腎上腺軸抑制，此為藥物類別的一般性考量，並非本報告資料所載之 clobetasone 專屬資訊。

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測適應症均僅有模型預測（L5），沒有任何臨床試驗或文獻佐證，且原適應症與作用機轉資料也缺漏。
- 皮膚 T 細胞淋巴瘤相關預測有類別層級的合理性，可列為研究問題；其餘多項預測（如囊性畸胎瘤、脊髓皮樣囊腫、腎病症候群）缺乏合理機轉，不建議推進。

**若要推進需要：**
- 取得香港衛生署仿單，補齊核准適應症、警語與禁忌症
- 補充 clobetasone 的作用機轉資料（如查詢 DrugBank）
- 系統性檢索 clobetasone 或同類中效外用類固醇用於早期蕈樣肉芽腫的臨床資料
- 評估與其他外用類固醇（如較高效價者）相比，使用 clobetasone 的合理性與必要性
- 如決定推進，設計小規模探索性研究並規劃 HPA 軸抑制的安全監測

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「已有 4 張有效許可證」→ 指向快速總覽與許可證表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

