---
layout: default
title: Sotatercept
parent: 僅模型預測 (L5)
nav_order: 830
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Sotatercept：預測新適應症為急性淋巴性白血病（證據等級 L5）。原適應症：許可證資料未載明"
monitor_inn: "Sotatercept"
predicted_indications: ["acute lymphoblastic leukemia (disease)", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "drug-induced osteoporosis", "diabetic cataract", "HER2 positive breast carcinoma", "transitional cell carcinoma", "prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma", "infiltrating bladder urothelial carcinoma sarcomatoid variant"]
---

# Sotatercept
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

## Sotatercept：從（原適應症資料未提供）到急性淋巴性白血病
{: .text-alpha }

## 一句話總結

Sotatercept 是一種活化素受體 IIA 融合蛋白（activin receptor type IIA-Fc），在香港已有上市許可證，但本次compiled 的許可證資料未載明原核准適應症。
TxGNN 模型預測它可能對**急性淋巴性白血病 (Acute Lymphoblastic Leukemia)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅屬模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 許可證資料未載明 |
| 預測新適應症 | 急性淋巴性白血病 (Acute Lymphoblastic Leukemia) |
| TxGNN 預測分數 | 0.9978 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Sotatercept 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Sotatercept-csrk 是一種重組活化素受體 IIA 型-Fc（ActRIIA-Fc）融合蛋白，為活化素訊號傳遞抑制劑，可與活化素 A 及其他 TGF- β 超家族配體結合。因此，sotatercept-csrk 可改善促增生（ActRIIA/Smad2/3 介導）與抗增生（BMPRII/Smad1/5/8 介導）訊號傳遞之間的平衡，從而調節血管增生。」英文原文："Sotatercept-csrk, a recombinant activin receptor type IIA-Fc (ActRIIA-Fc) fusion protein, is an activin signaling inhibitor that binds to activin A and other TGF- β superfamily ligands. As a result, sotatercept-csrk improves the balance between the pro-proliferative (ActRIIA/Smad2/3-mediated) and anti-proliferative (BMPRII/Smad1/5/8-mediated) signaling to modulate vascular proliferation."（[DailyMed: Winrevair (sotatercept-csrk) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21693ee2-cd23-4137-ac67-066bb3a4a9b7)，版本日期 2026-09-21；查閱日期 2026-11-19）。根據本報告所整理的資訊，Sotatercept 是一種活化素受體 IIA-Fc 融合蛋白，作為活化素及其他 TGF-β 超家族配體（如 GDF）的「配體陷阱」。

活化素／TGF-β 訊號會影響造血作用與骨髓微環境，這是它與白血病之間唯一的理論連結。但此連結屬推測性質，沒有直接的機轉或臨床證據。0.9978 的 TxGNN 模型（深度學習）分數僅是計算模型的預測結果，可能反映模型從相關疾病間學到的相似性，並非生物學證據，不能視為療效證據。

**其他預測適應症（皆為 L5，僅有模型預測）：**

| 排名 | 預測適應症 | TxGNN 分數 | 建議 | 簡述 |
|------|-----------|-----------|------|------|
| 2 | 重度非增殖性糖尿病視網膜病變 | 0.9977 | Hold | TGF-β／活化素與視網膜血管重塑有關，但 Sotatercept 有出血相關不良事件（如鼻出血、微血管擴張），需專門評估 |
| 3 | 糖尿病視網膜病變 | 0.9972 | Hold | 理由同上；血管性眼疾需特別謹慎 |
| 4 | 藥物誘發性骨質疏鬆 | 0.9965 | Research Question | 活化素 A 抑制成骨細胞並促進破骨細胞生成；同類 ActRIIA-Fc 藥物在前臨床與早期人體研究中提高骨密度，機轉上最為合理 |
| 5 | 糖尿病白內障 | 0.9949 | Hold | TGF-β 與水晶體上皮間質轉化有關，但全身性生物製劑用於此適應症的可行性存疑 |
| 6 | HER2 陽性乳癌 | 0.9943 | Hold | 活化素訊號在腫瘤中具雙面性，抑制後的腫瘤學效應難以預測 |
| 7–10 | 泌尿上皮癌相關亞型（移行細胞癌、前列腺尿道泌尿上皮癌、腎盂肉瘤樣移行細胞癌、膀胱浸潤性肉瘤樣變異型） | 0.9934–0.9939 | Hold | 僅有 TGF-β／EMT 的推測；相近分數可能反映本體論相近性，並非獨立佐證 |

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
| HK-68795 | WINREVAIR POWDER FOR SOLUTION FOR INJECTION 60MG | 單一成分 | MERCK SHARP & DOHME (ASIA) LTD | 有效 |
| HK-68794 | WINREVAIR POWDER FOR SOLUTION FOR INJECTION 45MG | 單一成分 | MERCK SHARP & DOHME (ASIA) LTD | 有效 |
| HK-68792 | WINREVAIR POWDER AND SOLVENT FOR SOLUTION FOR INJECTION 45MG | 單一成分 | MERCK SHARP & DOHME (ASIA) LTD | 有效 |
| HK-68793 | WINREVAIR POWDER AND SOLVENT FOR SOLUTION FOR INJECTION 60MG | 單一成分 | MERCK SHARP & DOHME (ASIA) LTD | 有效 |

<!-- licenses:end -->

上表所列許可證均為單方製劑，持證商為 MERCK SHARP & DOHME (ASIA) LTD。

<!-- review:begin hk-lic-20261201s-sotatercept-1 -->

> **查核更正（2026-12-01）**：原文為「上述 4 張許可證均為單方製劑，狀態有效，」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-sotatercept-1 -->

---

<!-- review:begin hk-lf-20261225-sotatercept-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Sotatercept 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | sotatercept | 2 |
| 有效成分組合（註冊名單原文） | -; sotatercept | 2 |
| 註冊證持有商 | MERCK SHARP & DOHME (ASIA) LTD | 4 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-sotatercept-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

另外，針對各預測適應症的評估提示：Sotatercept 與出血相關不良事件（如鼻出血、微血管擴張）有關，若考慮用於視網膜血管疾病，需專門評估；用於腫瘤時，活化素訊號在部分情境具腫瘤抑制作用，抑制後的腫瘤學效應難以預測。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 首要預測（急性淋巴性白血病）僅有 TxGNN 模型分數，無任何臨床試驗或文獻，證據等級為 L5，機轉連結也屬推測。
- 在所有預測中，藥物誘發性骨質疏鬆的機轉最合理，可作為研究問題（Research Question）優先探討。

**若要推進需要：**
- 補齊香港仿單的核准適應症、警語與禁忌症資料
- 取得詳細的作用機轉資料
- 針對首要預測及藥物誘發性骨質疏鬆進行系統性文獻與試驗檢索，並設計前臨床驗證
- 針對出血風險及對骨骼、血管與腫瘤組織的影響，建立專門的安全性評估計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Winrevair (sotatercept-csrk) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21693ee2-cd23-4137-ac67-066bb3a4a9b7) |
| 2026-12-01 | 「上述 4 張…狀態有效」→「上表所列均為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

