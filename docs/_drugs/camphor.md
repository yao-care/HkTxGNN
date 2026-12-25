---
layout: default
title: Camphor
parent: 僅模型預測 (L5)
nav_order: 150
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Camphor：預測新適應症為偏頭痛 (Migraine Disorder)（證據等級 L5）。原適應症：目前缺乏已登錄的核准適應症文字"
monitor_inn: "Camphor"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "erectile dysfunction (disease)", "pulmonary hypertension", "kyphoscoliotic heart disease", "ulerythema ophryogenesis", "Raynaud disease", "atrophoderma vermiculata", "Tourette syndrome"]
---

# Camphor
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

## Camphor（樟腦）：從外用止痛與抗刺激製劑到偏頭痛
{: .text-alpha }

## 一句話總結

Camphor 是多種外用軟膏、藥膏、膏藥與藥油的成分，香港含本藥成分的許可證皆為複方，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。
TxGNN 模型預測它可能對**偏頭痛 (Migraine Disorder)** 有效。
目前**沒有臨床試驗**，僅有 **3 篇間接文獻**（皆為病例報告、病例系列或回顧），另有一篇 2026 年動物實驗支持相近的偏頭痛亞型。證據仍屬研究假說階段。

<!-- review:begin hk-lic-20261117-camphor-1 -->

> **查核更正（2026-11-24）**：原文為「Camphor 是多種外用軟膏、藥膏、膏藥與藥油的成分，在香港有 20 張有效許可證。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為複方，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-camphor-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 目前缺乏已登錄的核准適應症文字（許可證資料中適應症欄位皆為空白） |
| 預測新適應症 | 偏頭痛 (Migraine Disorder) |
| TxGNN 預測分數 | 0.9985 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 77 張／共 77 張） |
| 許可證數 | 77 張（有效 77 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。根據已知資訊，Camphor 是 TRPV1、TRPA1、TRPM8 的調節劑，外用時具有抗刺激（counter-irritant）、清涼與止痛作用。這些受器與疼痛傳導相關，因此機轉上可能與頭痛的疼痛路徑有關。

在偏頭痛的相關研究中，直接證據很少：
- 2026 年一項動物實驗（PMID 42849823）指出，天然 (+)-camphor 可緩解利血平誘發、伴隨局部腦血管痙攣的偏頭痛模型，可能透過抑制 p38β MAPK/ATF2 路徑。這項證據屬於「偏頭痛感受性（migraine with or without aura, susceptibility to）」這個預測項目，是目前最直接的機轉線索。
- Camphor 也是菊蒿（feverfew）精油的成分，而菊蒿是傳統的偏頭痛草藥，但這只是間接關聯。
- 另有病例報告顯示，含樟腦與尤加利精油的牙膏與叢集性頭痛發作在時間上相關，這反而提示 Camphor 可能**誘發**或加重頭痛，而不是治療頭痛。

整體而言，0.9985 的分數只是計算預測，並非臨床證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [34373243](https://pubmed.ncbi.nlm.nih.gov/34373243/) | 2021 | 病例報告 | BMJ Case Reports | 2 例叢集性頭痛與使用含樟腦、尤加利精油的牙膏在時間上相關 |
| [35856604](https://pubmed.ncbi.nlm.nih.gov/35856604/) | 2022 | 病例系列 | Headache | 5 例叢集性頭痛與含促痙攣精油的牙膏相關；精油可能誘發癲癇並使偏頭痛惡化 |
| [27058833](https://pubmed.ncbi.nlm.nih.gov/27058833/) | 2016 | 回顧 | Z Kinder Jugendpsychiatr Psychother | 1940–50 年代兒童與青少年神經精神藥物治療的歷史分析，與樟腦偏頭痛療效無直接關係 |

**補充（相關預測項目）：** 針對「偏頭痛感受性」的動物研究（PMID 42849823，2026 年，*Journal of Ethnopharmacology*），顯示天然 (+)-camphor 在利血平誘發的偏頭痛模型中有緩解作用。這是前臨床證據，非人體研究。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-58885 | MENTHOLATUM OINT | 複方 | MENTHOLATUM (ASIA PACIFIC) LIMITED | 有效 |
| HK-58884 | MENTHOLATUM OINT | 複方 | MENTHOLATUM (ASIA PACIFIC) LIMITED | 有效 |
| HK-54063 | KUMMEL OINTMENT | 複方 | KWONG TAI PHARMACOLOGICAL TRADING CO LTD | 有效 |
| HK-31313 | DELTAPHOR LOTION | 複方 | MEYER PHARMACEUTICALS LTD | 有效 |
| HK-55838 | VICKS VAPORUB OINT | 複方 | PROCTER & GAMBLE HK LTD | 有效 |

上表列出其中 5 張（共 77 張）。

<!-- licenses:end -->

以上列出部分主要許可證，香港含本藥成分的許可證皆為複方，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。從品名可知多為外用的軟膏、乳膏、藥油、噴霧或貼布。

<!-- review:begin hk-lic-20261117-camphor-2 -->

> **查核更正（2026-11-24）**：原文為「以上列出 5 張主要許可證，共 20 張有效單一成分許可證，無已註銷者。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為複方，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-camphor-2 -->

---

<!-- review:begin hk-lf-20261225-camphor-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Camphor 在資料中有 77 項註冊，其中 77 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | camphor; eucalyptus oil; menthol; methyl salicylate | 8 |
| 有效成分組合（註冊名單原文） | camphor; menthol; phenol; salicylic acid | 5 |
| 有效成分組合（註冊名單原文） | camphor; menthol; methyl salicylate | 4 |
| 有效成分組合（註冊名單原文） | calamine; camphor; diphenhydramine hydrochloride; menthol; zinc oxide | 4 |
| 有效成分組合（註冊名單原文） | borneol; camphor; menthol; methyl salicylate; thymol | 4 |
| 有效成分組合（註冊名單原文） | camphor; eucalyptus oil; menthol | 3 |
| 有效成分組合（註冊名單原文） | 其餘 40 項 | 49 |
| 註冊證持有商 | MEYER PHARMACEUTICALS LTD | 11 |
| 註冊證持有商 | MARCHING PHARMACEUTICAL LIMITED | 5 |
| 註冊證持有商 | MENTHOLATUM (ASIA PACIFIC) LIMITED | 4 |
| 註冊證持有商 | HAW PAR BROTHERS INTERNATIONAL (H K) LTD | 4 |
| 註冊證持有商 | HISAMITSU PHARMACEUTICAL (HONG KONG) CO., LIMITED | 4 |
| 註冊證持有商 | 其餘 32 項 | 49 |
| 製劑類別 | 複方 | 77 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 77 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-camphor-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

另外，本次彙整的預測資料指出：
- 有病例報告顯示含樟腦精油與叢集性頭痛發作相關，可能加重頭痛。
- 樟腦在較高劑量下具神經毒性（有癲癇風險）。
- 一項大鼠口服急性毒性研究（PMID 27955803）觀察到組織氧化壓力與病理變化，提示口服的安全顧慮。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 偏頭痛的證據僅有前臨床動物實驗與間接病例報告，沒有任何人體臨床試驗；而且部分病例報告提示樟腦可能誘發頭痛，與預測方向相反。
- 作用機轉資料與安全性資料都有缺口，目前只適合列為研究問題。

**若要推進需要：**
- 補齊 DrugBank 的作用機轉（MOA）與香港衛生署仿單的警語、禁忌資料
- 確認各許可證的核准適應症與劑型
- 評估外用與頭痛部位使用的可行性（吸收、皮膚刺激、神經毒性風險）
- 進一步的動物實驗驗證，再設計小規模探索性臨床試驗
- 釐清樟腦究竟是緩解還是誘發頭痛的劑量與暴露條件

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「Camphor 是多種外用軟膏、藥膏、膏藥與藥油的成分，在香港有 20 張有效許」→「Camphor 是多種外用軟膏、藥膏、膏藥與藥油的成分，香港」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-24 | 「以上列出 5 張主要許可證，共 20 張有效單一成分許可證，無已註銷者。」→「以上列出部分主要許可證，香港含本藥成分的許可證皆為複方，張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 77 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

