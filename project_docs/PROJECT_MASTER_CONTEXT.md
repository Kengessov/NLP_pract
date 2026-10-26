# PROJECT_MASTER_CONTEXT — Multilingual Toxicity Detection (KK / RU / EN)

> Академический исследовательский проект. Приоритеты: воспроизводимость, целостность данных, единая методика, честное сравнение моделей.
> Этот документ описывает **методологию**; фактическое состояние архива см. в DATA_INVENTORY / NOTEBOOK_INVENTORY / PROJECT_BLOCKERS.

## 1. Цель
Сравнить архитектуры детекции токсичности для казахского (KK), русского (RU) и английского (EN): sparse TF-IDF, subword (fastText),
multilingual Transformer (frozen и LoRA), cross-lingual transfer, joint training, качество разметки, shortcut learning, end-to-end каскад.

## 2. Разделение по языкам (ключевое решение)
Для каждого языка — свои M1–M5, свои данные, split'ы, чекпоинты, предсказания, метрики, конфиги. Языки **не** смешиваются по умолчанию.
Joint training = эксперимент E3, cross-lingual transfer = эксперимент E2. Стандартные сравнения M1–M5 — монолингвальные.

## 3. Двухстадийная архитектура
- **Stage 1** — бинарная: NON_TOXIC / TOXIC (по политике разметки языка).
- **Stage 2** — тип токсичности: INSULT / HATE / THREAT (взаимоисключающие в KK/RU gold-схеме); обучается только на токсичных примерах с валидной разметкой типа.
- **Каскад**: Text → Stage 1 → (TOXIC) → Stage 2. Stage 2 также оценивается отдельно на gold-токсичных (Oracle Stage 2). Каскад = E5.

| Язык | Stage 1 | Stage 2 |
|---|---|---|
| KK | да | да |
| RU | да | да, но THREAT катастрофически мал |
| EN | да (any_of_six) | **нет** (Jigsaw multi-label ≠ 3-class; произвольный mapping запрещён) |

## 4. Данные
**KK** — `KZ/kz_toxicity_merged (1).tsv`: промежуточный файл (12 569 строк, 12 колонок). Одобренный внешний пакет KK: Train 14 502 / Val 1 817 / Test 1 824 (Test **LOCKED**). Это разные версии — не подменять молча.
Политика KK: мат без цели = NON_TOXIC; прямое оскорбление личности = INSULT; атака на защищённую группу = HATE; явная физическая угроза = THREAT; новости/игры/художка/цитаты/обучение не токсичны автоматически.

**RU** — `RU/ru_toxicity_gold_annotation (1).csv` (14 412 × 8). Нет `labeled_by`, `severity`, `label_quality` — не выдумывать. THREAT после строгой фильтрации = 4 примера: надёжная генерализация невозможна, ограничение всегда явно указывать, синтетику не создавать.

**EN** — Jigsaw (`ENG/train.csv` 159 571; test/test_labels/sample_submission по 153 164). Правило `EN_BINARY_RULE = any_of_six`. В Jigsaw «obscene» без адресата = TOXIC, в KK/RU — нет → метрики EN **не эквивалентны** KK/RU. test_labels содержит -1 (не оценивались); test-файлы — только финальная оценка.

## 5. Split'ы и утечки
Seed 42. Для каждого языка — замороженные неизменяемые Train/Val/Test; все M1–M5 одного языка используют **одни и те же sample_id**.
Ожидаются `Toxicity_Detection/splits/{LANG}_stage{1,2}_{train,val,test}_ids.csv` и `splits/data_card.json` (в архиве отсутствуют).
Проверки: уникальность ID, пропуски, пересечения между split'ами, exact / normalized / near-duplicate, SHA-256 файлов и манифестов.
**Test не используется** для обучения, подбора C, порогов, early stopping, выбора модели.

## 6. Политика качества разметки
Поля: confidence, review_required, labeled_by, label_quality, annotation_note — не использовать как признаки; не у всех языков есть все поля.
Рассматриваемая схема C: Full Train → Full/Clean Val и Clean Train → Full/Clean Val (4 комбинации). Clean = `review_required == NO` и `confidence ∈ {HIGH, MEDIUM}`; пропуск ≠ clean.
Фильтрация конфигурируема и протоколируется; исходные данные не удаляются; решение по каждому языку должен заморозить пользователь.

## 7. Модели M1–M5 (архивные референс-настройки)
- **M1** TF-IDF (word 1–2, min_df=2; char_wb 2–5, min_df=3; sublinear_tf) → LogisticRegression (C=1.0, max_iter=2000, lbfgs, balanced, seed 42).
- **M2** те же признаки → LinearSVC (C=1.0, balanced, max_iter=5000, dual=auto); только `decision_function`.
- **M3** официальный supervised fastText (lr=0.1, epoch=25, wordNgrams=2, dim=100, minCount=2, bucket=200000, softmax, seed=42, thread=1); lowercase + удаление пунктуации только для train-файла fastText; oversampling только train, с отчётом original/effective counts.
- **M4** xlm-roberta-base заморожен, mean pooling по attention mask, кэш эмбеддингов, LogisticRegression (balanced), max_length=256. CPU-caps EN (20 000/4 000/4 000) — только ограниченный прогон.
- **M5** XLM-R + LoRA (r=16, alpha=32, dropout=0.1, target query/value, bias none, SEQ_CLS); max_length=256, batch 16, grad_accum 2, lr 2e-4, 5 эпох, AdamW wd 0.01, cosine, warmup 10 %, clip 1.0, class-weighted CE, лучший чекпоинт по val Macro-F1. Для RTX 5060 (8 GB) — настраиваемые batch/OOM-recovery.

## 8. Эксперименты
E0 shortcut learning (A: источник по тексту, B: только форматные признаки, C: raw vs normalized) · E1 сравнение M1–M5 · E2 zero-shot transfer · E3 joint training · E4 human vs rule · E5 cascade · E6 shared encoder + 2 heads · E7 ablations (каждая с гипотезой).

## 9. Метрики
Stage 1: Accuracy, Precision, Recall, Macro-F1 (главная), Weighted-F1, Balanced Acc, ROC-AUC, PR-AUC, per-class, confusion matrix, PR curves.
Stage 2: Accuracy, Macro-F1, Weighted-F1, per-class P/R/F1, confusion matrix. Всегда указывать support. Различать train / model-selection val / secondary val / final test. Bootstrap 95 % CI для финального теста. Скоры не называть калиброванными вероятностями.

## 10. Сопоставимость
Для одного языка M1–M5: те же split-ID, та же целевая переменная, та же политика качества, те же метрики. Нельзя сравнивать FAST_DEV_RUN или CPU-capped с full-data.

## 11. Воспроизводимость и железо
Seed 42; фиксировать хеши данных/манифестов, счётчики, гиперпараметры, версии пакетов, железо, время, чекпоинты, предсказания. Отдельные выходные папки на язык/модель.
Железо: Windows, Anaconda, RTX 5060 8 GB, 32 GB RAM, 2–4 независимых компьютера (VRAM не суммируется). Классика и fastText — CPU; M4 (эмбеддинги) и M5 — GPU.

## 12. Правила для ноутбуков
Один ноутбук на задачу; Markdown-секции; настраиваемые пути; валидация схем; сохранение sample_id; учёт исключённых; без выдуманных результатов; переносимость на Windows; FAST_DEV_RUN только как явно помеченный smoke-test; никакого тихого ограничения данных или смены устройства.
