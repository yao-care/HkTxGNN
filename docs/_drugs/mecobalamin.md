---
layout: default
title: Mecobalamin
parent: 僅模型預測 (L5)
nav_order: 555
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Mecobalamin：預測新適應症為硬化性膽管炎 (Sclerosing Cholangitis)（證據等級 L5）。原適應症：資料中未載明"
monitor_inn: "MECOBALAMIN"
predicted_indications: ["sclerosing cholangitis", "multiple endocrine neoplasia", "bone Paget disease"]
---

# Mecobalamin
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

## Mecobalamin：從（原適應症未載明）到硬化性膽管炎
{: .text-alpha }

## 一句話總結

Mecobalamin（甲鈷胺）是活性型維生素 B12，在香港已有多張單方許可證，但目前編譯的資料中未載明原核准適應症。
TxGNN 模型預測它可能對**硬化性膽管炎 (Sclerosing Cholangitis)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料中未載明 |
| 預測新適應症 | 硬化性膽管炎 (Sclerosing Cholangitis) |
| TxGNN 預測分數 | 0.9950 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效 6 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。Mecobalamin 是維生素 B12 的活性型態，一般認為參與甲基化與單碳代謝，並支持神經健康。但這屬於一般背景知識，並非本次資料所提供的機轉證據。

目前資料中無法確認硬化性膽管炎與 Mecobalamin 之間存在機轉上的關聯。膽汁淤積或免疫介導的膽管損傷，與 B12 的已知作用並無明確連結。0.995 的高分只代表模型運算結果，不等於有生物學或臨床證據。

其他預測適應症同樣只有模型分數、沒有證據：多發性內分泌腫瘤 (0.9934，為基因突變驅動的遺傳性腫瘤症候群，機轉上看不出關聯)，以及骨佩吉特氏病 (0.9931，B12 與同半胱胺酸代謝和骨代謝的關係僅是間接背景知識)。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-51127 | LICHEIN CAP 0.5MG | 單一成分 | HITPHARM PHARMACEUTICAL CO LTD | 有效 |
| HK-68347 | MEDBALCO TABLETS 500MCG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-54285 | NORCOBAL TAB 0.5MG | 單一成分 | JINDUN PHARMA (H.K.) LIMITED | 有效 |
| HK-58968 | COMESGEN TAB 500 MCG | 單一成分 | MAIN LIFE CORP LTD | 有效 |
| HK-64652 | METHYCOBAL INJECTION 500 MCG/ML | 單一成分 | EISAI (HONG KONG) COMPANY LIMITED | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

另有 HK-30872（METHYCOBAL TAB 500UG）。香港含本藥成分的許可證皆為單方製劑。

<!-- review:begin hk-lic-20261201s-mecobalamin-1 -->

> **查核更正（2026-12-01）**：原文為「6 張許可證皆為有效的單方製劑，無已註銷者。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-mecobalamin-1 -->

<!-- review:begin hk-lf-20261225-mecobalamin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Mecobalamin 在資料中有 6 項註冊，其中 6 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | mecobalamin | 6 |
| 註冊證持有商 | EISAI (HONG KONG) COMPANY LIMITED | 2 |
| 註冊證持有商 | HITPHARM PHARMACEUTICAL CO LTD | 1 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 1 |
| 註冊證持有商 | JINDUN PHARMA (H.K.) LIMITED | 1 |
| 註冊證持有商 | MAIN LIFE CORP LTD | 1 |
| 製劑類別 | 單一成分 | 6 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-mecobalamin-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自 TxGNN 知識圖譜的藥物－疾病關係，並非仿單內容）：鉀缺乏症、慢性萎縮性胃炎、Leber 遺傳性視神經病變。
- **藥物交互作用**（共 13 筆）：
  - 中度：三氧化二砷 (Arsenic trioxide)、氯黴素 (Chloramphenicol)
  - 輕度：組織胺 H2 受體拮抗劑（Famotidine、Ranitidine、Cimetidine、Nizatidine 等）及氫離子幫浦抑制劑（Omeprazole、Esomeprazole、Lansoprazole、Pantoprazole、Rabeprazole、Dexlansoprazole 等）

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 三個預測適應症皆只有模型分數，沒有臨床試驗、文獻或機轉資料支持，證據等級為 L5。
- 作用機轉與原適應症資料缺漏，無法評估與硬化性膽管炎的關聯。

**若要推進需要：**
- 取得香港衛生署仿單，確認原核准適應症、警語與禁忌。
- 補充 Mecobalamin 的作用機轉資料（如 DrugBank）。
- 進行文獻與臨床試驗檢索，確認 B12 或 Mecobalamin 與硬化性膽管炎是否有任何研究。
- 若有初步證據，再評估給藥途徑與目標族群的可行性，並完成安全性篩選。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「6 張皆有效單方，無已註銷」→「皆為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

