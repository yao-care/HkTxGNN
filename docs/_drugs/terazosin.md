---
layout: default
title: Terazosin
parent: 僅模型預測 (L5)
nav_order: 862
evidence_level: L5
indication_count: 10
monitor_inn: "TERAZOSIN"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "alopecia", "migraine disorder", "migraine with brainstem aura", "Raynaud disease", "Ambras type hypertrichosis universalis congenita", "manic bipolar affective disorder", "kyphoscoliotic heart disease"]
last_modified_at: 2026-11-24
description: "Terazosin：預測新適應症為頭皮單純性毛髮稀少症 (hypotrichosis simplex of the scalp)（證據等級 L5）。香港藥劑製品註冊：20 張（有效 20 張）"
---

# Terazosin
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

## Terazosin: 頭皮單純性毛髮稀少症 (hypotrichosis simplex of the scalp)
{: .text-alpha }

## 一句話總結

Terazosin 是一種 α1 腎上腺素受體拮抗劑，知識圖譜中記錄的原適應症為高血壓與良性前列腺增生。
TxGNN 模型排名第 1 的預測為「頭皮單純性毛髮稀少症」，但該預測完全沒有研究支持。本報告同時指出，在有文獻的預測中，**雷諾氏病 (Raynaud Disease)** 是機轉上最合理者，目前僅有 **1 篇 1997 年臨床報告**，**無臨床試驗登記**。

> 說明：排名第 1 的「頭皮單純性毛髮稀少症」沒有任何臨床試驗或文獻，證據等級為 L5。以下快速總覽以排名第 1 的預測呈現，之後再補充有文獻佐證的次要候選。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症（知識圖譜記錄） | 本地許可證資料未記載適應症 |
| 預測新適應症（排名第 1） | 頭皮單純性毛髮稀少症 (hypotrichosis simplex of the scalp) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 20 張／共 20 張） |
| 許可證數 | 20 張（有效 20 張） |
| 建議決策 | Hold |

香港許可證資料中未載明核准適應症文字，因此無法由本次資料確認香港的核准適應症。上列原適應症僅是知識圖譜中的關係記錄，不代表已核准。

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Terazosin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「良性前列腺增生 與良性前列腺增生（BPH）相關之症狀與膀胱出口阻塞有關，膀胱出口阻塞包含兩個潛在成分：靜態及動態。靜態成分與前列腺體積增大有關，其部分原因為前列腺基質中平滑肌細胞增生。[…] 阻斷 alpha-1 受體可降低尿道阻力，並可能緩解 BPH 症狀之阻塞及改善尿流 高血壓 terazosin 之作用機轉為選擇性阻斷腎上腺素受體之 alpha-1 亞型。」英文原文："Benign Prostatic Hyperplasia The symptoms associated with benign prostatic hyperplasia (BPH) are related to bladder outlet obstruction, which is comprised of two underlying components: static and dynamic. The static component is related to an increase in prostate size caused, in part by a proliferation of smooth muscle cells in the prostatic stroma. […] Blockade of the alpha-1 receptor decreases urethral resistance and may relieve the obstruction of BPH symptoms and improve urine flow Hypertension The mechanism of action of terazosin is selective blockade of the alpha-1 subtype of adrenergic receptors."（[DailyMed: Tezruly (terazosin) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69582e0c-6569-490c-8c14-999f3750336f)，版本日期 2025-04-18；查閱日期 2026-11-19）。Terazosin 屬於 α1 腎上腺素受體拮抗劑，一般認為作用為放鬆血管與前列腺平滑肌，這是類別層級的知識，並非本次資料所載。

就排名第 1 的「頭皮單純性毛髮稀少症」而言，這是一種遺傳性毛囊疾病，α1 阻斷與其之間沒有已知的直接機轉。唯一可推測的關聯是頭皮微循環的血管擴張，但缺乏資料支持。分數來自 TxGNN 模型（深度學習），較可能反映模型學到的相關疾病之間的相似性，而非生物學證據。同樣的判斷也適用於排名第 2 的先天性毛髮稀少伴粟丘疹、第 3 的瀰漫性斑禿與第 8 的 Ambras 型全身性多毛症，這些預測皆無試驗或文獻。

**有文獻佐證的次要候選：**
- **雷諾氏病（排名 7，分數 0.9983）**：機轉最具說服力，α1 阻斷可減少指端血管的交感神經收縮。1997 年一份報告顯示，terazosin 可減少特發性與繼發性雷諾氏現象患者的血管痙攣發作次數、強度與持續時間。
- **偏頭痛（排名 5，分數 0.9992）**：有 1994 年小型開放性試驗與 1997 年 α1 阻斷劑預防偏頭痛的回顧，但證據老舊且樣本小。
- **禿髮（排名 4）**：僅有一篇心血管藥物肝外效應的回顧，並非針對 terazosin 的療效研究。

---

## 臨床試驗證據

排名第 1 的預測（頭皮單純性毛髮稀少症）：目前無相關臨床試驗登記。

其他有文獻的預測同樣沒有登記的臨床試驗。

---

## 文獻證據

排名第 1 的預測（頭皮單純性毛髮稀少症）：目前無相關文獻。

以下為其他預測適應症的相關文獻，僅供參考：

| PMID | 年份 | 類型 | 期刊 | 對應預測 | 主要發現 |
|------|-----|------|------|---------|---------|
| [9273472](https://pubmed.ncbi.nlm.nih.gov/9273472/) | 1997 | 臨床研究（設計未確認） | Minerva Cardioangiologica | 雷諾氏病 | Terazosin 減少特發性與繼發性雷諾氏現象的血管痙攣發作次數、強度與持續時間，並改善熱成像與超音波表現 |
| [7911406](https://pubmed.ncbi.nlm.nih.gov/7911406/) | 1994 | 小型臨床研究 | La Clinica Terapeutica | 偏頭痛 | 46 位無預兆偏頭痛患者的開放性試驗，探討 terazosin 與 buflomedil 的預防作用 |
| [9074296](https://pubmed.ncbi.nlm.nih.gov/9074296/) | 1997 | 回顧 | Headache | 偏頭痛 | 10 位患者使用 terazosin 或 doxazosin，除 1 位外頻率或嚴重度皆下降，但 5 位因副作用停藥 |
| [34779371](https://pubmed.ncbi.nlm.nih.gov/34779371/) | 2022 | 回顧 | Current Cardiology Reviews | 禿髮 | 心血管藥物的肝外效應回顧，提及 minoxidil 促進毛髮生長，並非 terazosin 專屬證據 |

---

## 香港上市資訊

資料中未提供劑型與核准適應症文字。以下列出 5 張主要許可證：

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-28971 | HYTRIN TAB 2MG | 單一成分 | ABBOTT LAB LTD | 有效 |
| HK-28970 | HYTRIN TAB 5MG | 單一成分 | ABBOTT LAB LTD | 有效 |
| HK-28972 | HYTRIN TAB 1MG | 單一成分 | ABBOTT LAB LTD | 有效 |
| HK-61096 | KOZOSIN TAB 1MG | 單一成分 | LSB (HK) LIMITED | 有效 |
| HK-52958 | TERAZO TAB 1MG | 單一成分 | EUROPHARM LAB CO LTD | 有效 |

上表列出其中 5 張（共 20 張）。

<!-- licenses:end -->

其餘 15 張包含 APO-TERAZOSIN、PMS-TERAZOSIN、TERAZOSIN-TEVA、TERADRIN、APT-TERASIN、RASINOL、TERASIN、KORUS-TERAZOSIN 等品牌。

---

<!-- review:begin hk-lf-20261225-terazosin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Terazosin 在資料中有 20 項註冊，其中 20 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | terazosin (as hydrochloride) | 20 |
| 註冊證持有商 | ABBOTT LAB LTD | 3 |
| 註冊證持有商 | HIND WING CO LTD | 3 |
| 註冊證持有商 | TRENTON-BOMA LTD | 3 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 3 |
| 註冊證持有商 | LSB (HK) LIMITED | 2 |
| 註冊證持有商 | 其餘 5 項 | 6 |
| 製劑類別 | 單一成分 | 20 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 20 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-terazosin-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關係**（非仿單內容）：多發性系統萎縮、姿勢性直立心搏過速症候群、姿勢性低血壓、陰莖異常勃起、術中虹膜鬆弛症候群。
- **藥物交互作用**：共查得 100 筆，以下為部分中度交互作用：
  - 皮質類固醇類：Hydrocortisone、Prednisone、Prednisolone、Dexamethasone、Betamethasone、Budesonide、Triamcinolone
  - SGLT2 抑制劑：Canagliflozin、Dapagliflozin、Empagliflozin、Ertugliflozin
  - 鴉片類：Morphine、Opium
  - 其他：Bupropion、Dronabinol、Nabilone
- **文獻提及的風險**：直立性低血壓與首劑暈厥，這在雷諾氏病與偏頭痛的預測評估中皆是重要的耐受性風險。

仿單的警語與禁忌資料尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**（針對排名第 1 的預測：頭皮單純性毛髮稀少症）

**理由：**
- 該預測僅有模型分數，沒有任何試驗或文獻，也沒有合理的機轉，證據等級為 L5。
- 相對地，雷諾氏病與偏頭痛可列為「研究問題」。但目前沒有任何研究直接且充分地支持這些適應症，且現有文獻老舊、規模小、設計未確認，不足以支持推進。

**若要推進需要：**
- 取得香港仿單的警語、禁忌與核准適應症文字，並補齊 DrugBank 的作用機轉資料。
- 針對雷諾氏病取得 PMID 9273472 全文，確認研究設計、樣本數與終點。
- 設計小型隨機對照試驗，納入血壓監測與首劑暈厥的防護措施。
- 毛髮相關預測在出現任何機轉或實驗證據前，不建議投入資源。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Tezruly (terazosin) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69582e0c-6569-490c-8c14-999f3750336f) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 20 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

