---
layout: default
title: Framycetin
parent: 僅模型預測 (L5)
nav_order: 402
drugbank_id: DB00452
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Framycetin：預測新適應症為硬化性膽管炎 (Sclerosing Cholangitis)（證據等級 L5）。原適應症：香港許可證未載明適應症文字"
monitor_inn: "Framycetin"
predicted_indications: ["sclerosing cholangitis", "urinary tract infection (disease)", "congenital prothrombin deficiency", "gonococcal urethritis", "Ureaplasma urethritis", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis"]
---

# Framycetin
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

## Framycetin：從（原適應症未載明）到硬化性膽管炎
{: .text-alpha }

## 一句話總結

Framycetin 是一種胺基糖苷類抗生素，口服吸收差，主要作用於腸道內或局部使用。
TxGNN 模型預測它可能對**硬化性膽管炎 (Sclerosing Cholangitis)** 有效，
但目前**沒有任何臨床試驗或文獻**支持，僅屬於模型的計算預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未載明適應症文字 |
| 預測新適應症 | 硬化性膽管炎 (Sclerosing Cholangitis) |
| TxGNN 預測分數 | 0.9966 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。Framycetin 屬於胺基糖苷類抗生素，這類藥物對革蘭氏陰性菌有廣泛活性，且 framycetin 口服吸收差，主要作用於腸道內。

理論上，腸道限制性抗生素可能影響腸－肝軸與微生物相關的膽道發炎，這也是口服 vancomycin 被研究用於原發性硬化性膽管炎的理由。不過，胺基糖苷類並非此疾病的既定治療類別，也沒有針對 framycetin 的試驗或文獻。

因此，0.997 的高分僅是計算預測，不能視為臨床有效的證據。

**其他預測適應症（皆為 L5、Hold，僅供參考）：**

| 排名 | 預測適應症 | TxGNN 分數 | 簡評 |
|------|-----------|-----------|------|
| 2 | 泌尿道感染 | 0.9942 | 對革蘭氏陰性菌有活性，生物學上合理；但全身吸收差且有腎毒性、耳毒性疑慮，不適合全身治療 |
| 3 | 先天性凝血酶原缺乏症 | 0.9941 | 未發現合理機轉；此分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病間相似性，而非生物學證據 |
| 4 | 淋球菌性尿道炎 | 0.9928 | 同類藥物曾用於淋病，但現行指引因抗藥性改用其他藥物 |
| 5 | Ureaplasma 尿道炎 | 0.9928 | 抗菌理由薄弱，一線為四環素與巨環內酯類 |
| 6 | 子宮發炎性疾病 | 0.9918 | 同類藥物（如 gentamicin）用於骨盆腔發炎，但 framycetin 全身吸收差 |
| 7 | 黃色肉芽腫性腎盂腎炎 | 0.9918 | 通常需手術合併抗生素，framycetin 不太可能適用 |

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67429 | CANAURAL EAR DROPS, SUSPENSION FOR DOGS AND CATS (VET) | 複方 | ALFAMEDIC LIMITED | 有效 |

<!-- licenses:end -->

此許可證為動物用（犬貓）耳用滴劑，製造商為 ALFAMEDIC LIMITED，並非人用藥品。

---

<!-- review:begin hk-lf-20261225-framycetin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Framycetin 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | diethanolamine fusidate; framycetin sulfate; nystatin; prednisolone | 1 |
| 註冊證持有商 | ALFAMEDIC LIMITED | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-framycetin-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測適應症都僅有模型預測，沒有臨床試驗或文獻（L5）。
- 香港唯一的許可證是動物用耳用滴劑，與預測的人類適應症之間缺乏直接關聯，且 framycetin 全身吸收差，並有腎毒性與耳毒性疑慮。

**若要推進需要：**
- 補充作用機轉資料（MOA），釐清腸道限制性抗生素與膽道發炎的關聯。
- 取得安全性資料（仿單警語與禁忌）。
- 進行文獻與臨床試驗的系統性檢索，確認硬化性膽管炎是否有胺基糖苷類的研究。
- 評估給藥途徑是否與預測適應症相容（目前許可證僅有耳用劑型）。
- 若仍想探索，可先進行前臨床研究，或與已有證據的 vancomycin 等腸道限制性抗生素比較。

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

