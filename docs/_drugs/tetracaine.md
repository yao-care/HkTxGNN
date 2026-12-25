---
layout: default
title: Tetracaine
parent: 僅模型預測 (L5)
nav_order: 867
drugbank_id: DB09085
evidence_level: L5
indication_count: 9
monitor_inn: "TETRACAINE"
predicted_indications: ["acrodermatitis chronica atrophicans", "neonatal dermatomyositis", "bronchitis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "acne keloid", "hydroa vacciniforme, familial", "amyopathic dermatomyositis", "cauda equina syndrome", "irritable bowel syndrome"]
last_modified_at: 2026-11-24
description: "Tetracaine：預測新適應症為慢性萎縮性肢端皮膚炎 (Acrodermatitis Chronica Atrophicans)（證據等級 L5）。原適應症：皮膚炎"
---

# Tetracaine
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

## Tetracaine：從皮膚炎到慢性萎縮性肢端皮膚炎（預測）
{: .text-alpha }

## 一句話總結

Tetracaine 是一種酯類局部麻醉藥，在知識圖譜中記錄的相關適應症為皮膚炎 (dermatitis)。
TxGNN 模型預測它可能對**慢性萎縮性肢端皮膚炎 (Acrodermatitis Chronica Atrophicans)** 有效，但目前**沒有任何臨床試驗或文獻**直接研究這個疾病，僅屬於模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 皮膚炎（知識圖譜中記錄的關聯，非香港許可證核准適應症；香港許可證未載明適應症文字） |
| 預測新適應症 | 慢性萎縮性肢端皮膚炎 (Acrodermatitis Chronica Atrophicans) |
| TxGNN 預測分數 | 0.9993 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Tetracaine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Tetracaine 會阻斷神經衝動起始及傳導所需之鈉離子通道，從而產生局部麻醉作用。」英文原文："Tetracaine blocks sodium ion channels required for the initiation and conduction of neuronal impulses thereby affecting local anesthesia."（[DailyMed: tetracaine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=01fba5f8-a60a-444c-9abd-299540b8815a)，版本日期 2026-08-28；查閱日期 2026-11-19）。Tetracaine 一般已知為局部麻醉藥，作用於鈉離子通道，但本報告所整理的資料未提供正式的 MOA 紀錄。

慢性萎縮性肢端皮膚炎是 Borrelia 感染所致的晚期皮膚病變。Tetracaine 沒有已知的抗菌或疾病修飾作用，最多只可能緩解疼痛或搔癢等症狀。這個高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而不是生物學證據。因此這個預測的合理性有限，需要實證資料才能支持。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-54171 | MINIMS TETRACAINE HYDROCHLORIDE EYE DROPS 1% (LAB CHAUVIN) | 單一成分 | BAUSCH & LOMB (HK) LTD | 有效 |
| HK-63840 | PLIAGLIS CREAM | 複方 | PROFESSIONAL QUALITY & REGULATORY RESOURCES LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-tetracaine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Tetracaine 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | tetracaine hydrochloride | 1 |
| 有效成分組合（註冊名單原文） | lignocaine; tetracaine | 1 |
| 註冊證持有商 | BAUSCH & LOMB (HK) LTD | 1 |
| 註冊證持有商 | PROFESSIONAL QUALITY & REGULATORY RESOURCES LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-tetracaine-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單文字）：癲癇、腎臟病、肝病、膽囊疾病、心臟病、心血管疾病、心臟驟停、心臟傳導疾病、呼吸衰竭、重症肌無力、神經肌肉接合部疾病、丁醯膽鹼酯酶缺乏、甲狀腺機能亢進（含葛瑞夫茲病、甲狀腺毒症）、葡萄膜炎、虹膜疾病、睫狀體疾病、眼部感染性疾病、結膜炎。
- **藥物交互作用**：共查得 32 筆，以下為部分項目：
  - 重大 (Major)：亞硝酸 (Nitrous acid)、脂質體布比卡因 (Bupivacaine liposome)
  - 中度 (Moderate)：磺胺類（Sulfasalazine、Sulfamethoxazole）、其他局部麻醉藥（Lidocaine、Benzocaine、Cocaine、Proparacaine、Oxybuprocaine、Cinchocaine）、苯二氮平類（Alprazolam、Clonazepam、Diazepam 等）
- **相關安全訊號**：關於另一個預測項目「馬尾症候群」，文獻顯示 tetracaine 經脊髓腔給藥與神經毒性有關，包括馬尾症候群、脊髓圓錐損傷及持續性感覺缺損，這是不良反應訊號而非治療證據。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測只有模型分數，沒有任何臨床試驗或文獻直接研究慢性萎縮性肢端皮膚炎，機轉上也找不到合理連結（證據等級 L5）。
- 其他預測項目（如痤瘡瘢痕疙瘩）的證據僅涉及雷射治療時的止痛，並非疾病治療。

**若要推進需要：**
- 取得 tetracaine 的正式作用機轉資料
- 取得香港仿單的警語、禁忌與核准適應症文字
- 找出 tetracaine 對 Borrelia 感染皮膚病變是否有任何前臨床或臨床資料
- 確認給藥途徑與劑型是否適用於該疾病

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: tetracaine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=01fba5f8-a60a-444c-9abd-299540b8815a) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

