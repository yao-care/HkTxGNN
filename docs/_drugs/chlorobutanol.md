---
layout: default
title: Chlorobutanol
parent: 僅模型預測 (L5)
nav_order: 187
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Chlorobutanol：預測新適應症為勃起功能障礙 (Erectile Dysfunction)（證據等級 L5）。原適應症：香港許可證未載明核准適應症（產品品名顯示為牙痛滴劑與乳膏類）"
monitor_inn: "Chlorobutanol"
predicted_indications: ["erectile dysfunction (disease)", "migraine disorder", "migraine with brainstem aura", "Tourette syndrome", "trichotillomania", "attention deficit-hyperactivity disorder", "localized pagetoid reticulosis", "faciodigitogenital syndrome", "atrophoderma vermiculata"]
---

# Chlorobutanol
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

## Chlorobutanol：從（原適應症未載明）到勃起功能障礙 (Erectile Dysfunction)
{: .text-alpha }

## 一句話總結

Chlorobutanol 是氯醛衍生物，具鎮靜、安眠與局部麻醉特性，主要用作防腐劑，目前在香港有含本藥成分的許可證（包括單一成分與複方製劑；張數見本頁快速總覽與「香港上市資訊」的許可證表）。
TxGNN 模型預測它可能對**勃起功能障礙 (Erectile Dysfunction)** 有效（分數 0.9979）。
但目前**沒有任何臨床試驗或文獻**支持這個預測，僅屬模型推論。

<!-- review:begin hk-lic-20261124b-chlorobutanol-1 -->

> **查核更正（2026-11-24）**：原文為「Chlorobutanol 是氯醛衍生物，具鎮靜、安眠與局部麻醉特性，主要用作防腐劑，目前在香港有 3 張有效許可證，皆為單方製劑。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證包括單一成分與複方製劑；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-chlorobutanol-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未載明核准適應症（產品品名顯示為牙痛滴劑與乳膏類） |
| 預測新適應症 | 勃起功能障礙 (Erectile Dysfunction) |
| TxGNN 預測分數 | 0.9979 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。根據已知資訊，Chlorobutanol 是氯醛衍生物，具鎮靜、安眠與局部麻醉作用，臨床上主要作為製劑的防腐劑。

現有資料中，沒有任何機轉路徑能把 Chlorobutanol 與勃起功能連結起來。0.9979 的高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據，不等於藥理上的合理性，也缺乏臨床或文獻佐證。因此目前不能認為這個預測有實質支持。

其他預測適應症同樣停留在模型層級，且都沒有試驗或文獻：

| 排名 | 預測適應症 | TxGNN 分數 | 備註 |
|------|-----------|-----------|------|
| 2 | 偏頭痛 (Migraine Disorder) | 0.9971 | 鎮靜或中樞抑制作用理論上可能影響頭痛症狀，但屬推測 |
| 3 | 腦幹先兆偏頭痛 | 0.9958 | 可能源自偏頭痛節點的相似性，無獨立證據 |
| 4 | 妥瑞氏症 (Tourette Syndrome) | 0.9954 | 僅可想像非特異性中樞抑制作用，無支持 |
| 5 | 拔毛症 (Trichotillomania) | 0.9950 | 分數來自 TxGNN 模型（深度學習），可能反映模型學到的神經精神疾病之間的相似性，並非生物學證據 |
| 6 | 注意力不足過動症 (ADHD) | 0.9941 | 鎮靜安眠類藥物無已知治療依據 |
| 8 | 局部性類佩吉特網狀細胞增生症 | 0.9920 | 罕見皮膚 T 細胞淋巴瘤變異型，無合理連結 |
| 9 | 面指趾生殖器症候群 | 0.9919 | 罕見遺傳發育疾病，小分子藥物不太可能改變其生物學 |
| 10 | 蠕蟲狀萎縮性皮膚病 | 0.9911 | 罕見皮膚萎縮性疾病，無支持 |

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
| HK-01662 | FACHEN TOOTHACHE DROPS | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-47618 | FAZIG TOOTHACHE DROPS | 複方 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-04644 | FUNGIFAX CREAM | 複方 | MEDIPHARMA LTD | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-chlorobutanol-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Chlorobutanol 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | chlorobutanol | 1 |
| 有效成分組合（註冊名單原文） | chlorobutanol; clove oil; creosote | 1 |
| 有效成分組合（註冊名單原文） | benzoic acid; camphor; chlorobutanol; methyl salicylate; undecenoic acid; zinc undecenoate | 1 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 2 |
| 註冊證持有商 | MEDIPHARMA LTD | 1 |
| 製劑類別 | 複方 | 2 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-chlorobutanol-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測適應症僅有 TxGNN 模型分數，沒有臨床試驗、文獻或明確機轉支持，證據等級為 L5。
- 作用機轉與香港仿單的警語及禁忌資料都缺失，目前無法進行安全性篩選。

**若要推進需要：**
- 補齊作用機轉（MOA）資料，確認是否存在連結勃起功能或偏頭痛等適應症的生物學路徑
- 取得香港衛生署仿單（警語、禁忌、核准適應症）並完成安全性評估
- 針對排名較前的適應症（勃起功能障礙、偏頭痛）進行系統性文獻與臨床試驗檢索
- 確認現有劑型（牙痛滴劑、乳膏等局部製劑）與預測適應症所需給藥途徑是否相容
- 若上述檢索皆無支持證據，建議不再投入資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「Chlorobutanol 是氯醛衍生物，具鎮靜、安眠與局部麻醉特性，主要用作防」→「Chlorobutanol 是氯醛衍生物，具鎮靜、安眠與局部」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

