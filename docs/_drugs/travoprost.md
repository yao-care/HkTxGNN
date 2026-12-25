---
layout: default
title: Travoprost
parent: 僅模型預測 (L5)
nav_order: 899
evidence_level: L5
indication_count: 10
monitor_inn: "TRAVOPROST"
predicted_indications: ["visceral calciphylaxis", "arterial thoracic outlet syndrome", "venous thoracic outlet syndrome", "neurogenic thoracic outlet syndrome", "vascular disease", "angiodysplasia of stomach", "blue toe syndrome", "lymphangiectasis", "idiopathic spontaneous coronary artery dissection", "hemangioendothelioma"]
last_modified_at: 2026-11-24
description: "Travoprost：預測新適應症為內臟鈣化防禦 (Visceral Calciphylaxis)（證據等級 L5）。原適應症：開角型青光眼、高眼壓症"
---

# Travoprost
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

## Travoprost：從開角型青光眼到內臟鈣化防禦（預測）
{: .text-alpha }

## 一句話總結

Travoprost 是前列腺素 F2α 類似物，原本用於**開角型青光眼 (open-angle glaucoma)** 與**高眼壓症 (ocular hypertension)**。
TxGNN 模型預測它可能對**內臟鈣化防禦 (Visceral Calciphylaxis)** 有效，但目前**沒有任何臨床試驗或文獻**直接研究這個疾病，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 開角型青光眼、高眼壓症（來自知識圖譜的記錄，香港許可證資料未載明適應症文字） |
| 預測新適應症 | 內臟鈣化防禦 (Visceral Calciphylaxis) |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 9 張／共 9 張） |
| 許可證數 | 9 張（有效 9 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Travoprost 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Travoprost 游離酸為一種前列腺素類似物，是選擇性 FP 前列腺素類受體致效劑，咸信其藉由增加葡萄膜鞏膜外流而降低 IOP。確切作用機轉目前尚不明。」英文原文："Travoprost free acid, a prostaglandin analog is a selective FP prostanoid receptor agonist, which is believed to reduce IOP by increasing uveoscleral outflow. The exact mechanism of action is unknown at this time."（[DailyMed: Travoprost Ophthalmic Soluton (travoprost) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=498a376e-a74e-48d8-a022-ad15a1ecadb5)，版本日期 2026-09-28；查閱日期 2026-11-19）。已知 travoprost 是前列腺素 F2α 類似物（FP 受體促效劑），以眼部局部給藥降低眼壓。

內臟鈣化防禦屬於血管鈣化相關疾病，與青光眼在病理上沒有已知關聯。目前沒有任何試驗或文獻將 travoprost 與血管鈣化或鈣化防禦連結。此外，眼用滴劑的全身暴露量極低，機轉上難以支持此預測。高分僅代表模型的計算結果，不是臨床證據。

其他排名靠前的預測（胸廓出口症候群、胃血管發育不良、藍趾症候群、淋巴管擴張、自發性冠狀動脈剝離等）同樣沒有任何研究支持。

## 臨床試驗證據

目前無相關臨床試驗登記（針對內臟鈣化防禦）。

補充說明：排名第 5 的「血管疾病」所配對到的 10 項試驗，內容皆為青光眼或高眼壓症（眼壓控制、結膜充血、固定複方等），並非血管疾病治療研究，應是關鍵字重疊所致。其中唯一與血管相關的 NCT00308945 為小型 Phase 4 研究（n=20），僅測量視網膜血管直徑與脈絡膜血流，屬間接的眼部血流動力學資料，不能支持血管疾病適應症。

## 文獻證據

目前無相關文獻（針對內臟鈣化防禦）。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66019 | TRAVOPROST RAFARM EYE DROPS 100MCG/2.5ML | 單一成分 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 有效 |
| HK-68280 | TRAVIOP PRESERVATIVE FREE EYE DROPS SOLUTION 0.004% W/V | 單一成分 | HIND WING CO LTD | 有效 |
| HK-65922 | TRAVOPROST NTC EYE DROPS 40MCG/ML | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |
| HK-67675 | TRAVOPROST-PHARMATHEN EYE DROPS 40MCG/ML | 單一成分 | I & C (HONG KONG) LIMITED | 有效 |
| HK-67670 | TRAVOPROST OPHTHALMIC SOLUTION 0.004% W/V | 單一成分 | PRIMAL CHEMICAL CO LTD | 有效 |

上表列出其中 5 張（共 9 張）。

<!-- licenses:end -->

<!-- review:begin hk-lic-20261201s-travoprost-1 -->

> **查核更正（2026-12-01）**：原文為「共 9 張有效許可證，上表僅列出 5 張。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-travoprost-1 -->

<!-- review:begin hk-lf-20261225-travoprost-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Travoprost 在資料中有 9 項註冊，其中 9 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | travoprost | 6 |
| 有效成分組合（註冊名單原文） | timolol (as maleate); travoprost | 3 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 3 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 2 |
| 註冊證持有商 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 1 |
| 註冊證持有商 | 其餘 1 項 | 1 |
| 製劑類別 | 單一成分 | 6 |
| 製劑類別 | 複方 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 9 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-travoprost-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌疾病關係（非仿單內容）**：葡萄膜炎、虹膜疾病、睫狀體疾病、全葡萄膜炎、虹膜炎、囊樣黃斑部水腫、黃斑部視網膜水腫。
- **藥物交互作用**：資料庫共記錄 49 筆，列出的項目（如 Calcitriol、Pantoprazole、Sucralfate、Morphine、Metformin、Omeprazole 等）嚴重程度皆為「未知」，無法據此判斷臨床意義。
- **個案警訊**：有一則個案報告（PMID 19107053）指出，Sturge-Weber-Krabbe 症候群（血管畸形疾病）患者使用 travoprost 後出現葡萄膜積液與滲出性視網膜剝離，對血管異常患者應謹慎。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 內臟鈣化防禦的預測僅來自模型計算，沒有任何直接研究，證據等級為 L5。
- 眼部局部給藥的全身暴露量極低，機轉上缺乏合理連結；現有血管相關資料僅為間接的眼部血流觀察，甚至有血管畸形患者的不良事件個案。

**若要推進需要：**
- 取得 travoprost 作用機轉資料，並探討 FP 受體與血管鈣化路徑是否有關聯
- 針對鈣化防禦進行前臨床或機轉研究（細胞或動物模型）
- 評估全身給藥可行性與安全性（目前僅有眼用劑型）
- 補齊香港仿單的警語與禁忌症資料

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Travoprost Ophthalmic Soluton (travoprost) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=498a376e-a74e-48d8-a022-ad15a1ecadb5) |
| 2026-12-01 | 「共 9 張有效，列 5 張」→ 刪除 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 9 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

