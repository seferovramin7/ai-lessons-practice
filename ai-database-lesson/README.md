# 🎓 AI Database Lesson - SQLAlchemy və Database İnteqrasiyası

Bu proyekt **Süni İntellekt və Database İnteqrasiyası** mövzusunda praktiki dərs materialıdır. Real dünyada AI sistemlərində istifadə olunan database texnologiyaları, ORM patterns, və LLM integration metodlarını öyrətmək üçün hazırlanmışdır.

## 🚀 Tez Başlanğıc (5 dəqiqə)

### 1️⃣ Quraşdırma

```bash
# Proyekt qovluğuna keçin
cd ai-database-lesson

# Virtual environment yaradın və aktivləşdirin
python -m venv .venv
source .venv/bin/activate  # Mac/Linux
# və ya: .venv\Scripts\activate  # Windows

# Paketləri quraşdırın
pip install -r requirements.txt
```

### 2️⃣ İlk Test

```bash
# İlk nümunəni işə salın
python main.py --example 1

# Və ya bütün nümunələri
python main.py --simple
```

**Gözlənilən nəticə:** ✅ Database bağlantısı uğurlu, SQLite faylı yaradıldı!

## 📚 Nümunələr

### 🎯 Mövcud Nümunələr (1-7)

1. **Database Bağlantısı** - SQLite bağlantısı və ilk sorğu
2. **Model Yaratma** - SQLAlchemy model və cədvəl yaratma
3. **CRUD Əməliyyatları** - Create, Read, Update, Delete
4. **Tranzaksiyalar** - Commit və Rollback konseptləri
5. **Chat Yaddaşı** - AI mesajlarının saxlanması
6. **AI Data Pipeline** - AI sorğuları və rate limiting
7. **Tam Demo** - Bütün mövzuları birləşdirən nümunə

### 🎮 İstifadə Üsulları

```bash
# Tək nümunə işə salmaq
python main.py --example 1

# Bütün nümunələri ardıcıl işə salmaq
python main.py --simple

# İnteraktiv menu
python main.py

# Kömək
python main.py --help
```

## 🏗️ Proyekt Strukturu

```
ai-database-lesson/
├── README.md              # Bu fayl - tam sənədləşdirmə
├── main.py                # Əsas proqram - menu və nümunə işə salma
├── requirements.txt       # Lazımı paketlər
├── .env.example          # Environment dəyişənləri nümunəsi
├── config/
│   ├── __init__.py       # Boş package fayl
│   └── database.py       # Database bağlantı konfiqurasiyası
├── examples/             # 7 sadə nümunə (əsas dərs materialı)
│   ├── 01_database_setup.py      # İlk bağlantı və SQLite testi
│   ├── 02_simple_models.py       # SQLAlchemy model yaratma
│   ├── 03_simple_crud.py         # Create, Read, Update, Delete
│   ├── 04_simple_transactions.py # Commit və Rollback
│   ├── 05_simple_chat_memory.py  # AI chat yaddaşı
│   ├── 06_simple_ai_data.py      # AI data pipeline və rate limiting
│   └── 07_simple_complete_demo.py # Bütün mövzuları birləşdirən demo
├── models/               # Boş (sadə nümunələr öz modelləri yaradır)
└── services/             # Boş (sadə nümunələr öz servislərini yaradır)
```

## 📄 Python Fayllarının Əhəmiyyəti

### 🎯 Əsas Fayllar

| Fayl | Əhəmiyyət | Təsvir |
|------|-----------|---------|
| **main.py** | 🔴 **Kritik** | Əsas giriş nöqtəsi. İnteraktiv menu, command-line argumentlər, nümunələri işə salma məntiq |
| **config/database.py** | 🟠 **Vacib** | Database bağlantı konfiqurasiyası. SQLite və PostgreSQL engine yaratma, session idarəetməsi |

### 📚 Nümunə Faylları (Dərs Materialı)

| Nümunə | Səviyyə | Mövzu | Əhəmiyyət |
|---------|---------|-------|-----------|
| **01_database_setup.py** | 🟢 Başlanğıc | İlk database bağlantısı və SQLite testi | İlk addım - mütləq başlanğıc |
| **02_simple_models.py** | 🟢 Başlanğıc | SQLAlchemy model yaratma, cədvəl yaratma | ORM əsasları |
| **03_simple_crud.py** | 🟡 Asan | CRUD əməliyyatları (Create, Read, Update, Delete) | Database əməliyyatları |
| **04_simple_transactions.py** | 🟡 Asan | Tranzaksiya idarəetməsi, Commit/Rollback | Məlumat təhlükəsizliyi |
| **05_simple_chat_memory.py** | 🟠 Orta | AI chat yaddaşı, mesaj əlaqələri | AI integration |
| **06_simple_ai_data.py** | 🟠 Orta | AI data pipeline, rate limiting, analitika | AI data management |
| **07_simple_complete_demo.py** | 🔴 Mürəkkəb | Bütün mövzuları birləşdirən tam demo | Final layihə |

### 🗂️ Package Faylları

| Fayl | Status | Məqsəd |
|------|--------|---------|
| **config/__init__.py** | Boş | Config package marker |
| **models/__init__.py** | Boş | Models package (sadə nümunələr öz modelləri yaradır) |
| **services/__init__.py** | Boş | Services package (sadə nümunələr öz servislərini yaradır) |

### 🎓 Öyrənmə Ardıcıllığı

1. **main.py** - Proqramı necə işə salmaq
2. **config/database.py** - Database bağlantısı necə işləyir  
3. **01_database_setup.py** - İlk bağlantı
4. **02_simple_models.py** - Model yaratma
5. **03_simple_crud.py** - Məlumatla işləmə
6. **04_simple_transactions.py** - Təhlükəsiz əməliyyatlar
7. **05_simple_chat_memory.py** - AI yaddaşı
8. **06_simple_ai_data.py** - AI data pipeline
9. **07_simple_complete_demo.py** - Final demo

## 🎯 Nə Öyrənəcəksiniz

### 📖 Nəzəri Bilik
- **Database Fundamentals**: Relational database prinsipləri
- **ORM Concepts**: Object-Relational Mapping nəzəriyyəsi
- **ACID Properties**: Database tranzaksiyalarının əsas prinsipləri
- **AI-Database Integration**: LLM sistemlərində database istifadəsi

### 💻 Praktiki Bacarıqlar
- **SQLAlchemy 2.0**: Modern ORM istifadəsi
- **Database Design**: Model yaratma və əlaqələr
- **CRUD Operations**: Məlumatla işləmə
- **Transaction Management**: Commit/Rollback
- **Memory Management**: AI chat yaddaşı
- **Rate Limiting**: API məhdudiyyətləri

## 🎪 Xüsusiyyətlər

### 🌟 Maksimal Sadəlik
- **Konkret Kod**: Hər nümunə ən sadə formada yazılıb
- **Mürəkkəbliksiz**: Artıq abstraksiya və ya nesting yoxdur
- **Başlanğıc Dostu**: Heç bir əvvəlki təcrübə tələb olunmur
- **Aydın Nəticələr**: Hər addımın nəticəsi görünür

### 🎯 İnteraktiv Öyrənmə
- **Rəngli Terminal**: Vizual feedback və progress tracking
- **Müstəqil Nümunələr**: Hər nümunə ayrıca işləyir
- **Real-time**: Database dəyişikliklərini canlı görün
- **Hands-on**: Kodu dəyişdirərək eksperiment edin

### 🎯 AI-Focused
- **Chat Memory**: AI söhbətlərinin saxlanması
- **Token Management**: LLM token sayma və optimallaşdırma
- **Rate Limiting**: API məhdudiyyətləri
- **Data Pipeline**: AI məlumatlarının emalı

## 🌱 Başlanğıc üçün Addım-addım

### 1️⃣ İlk Dəfə İstifadə Edənlər

```bash
# Sadə quraşdırma
pip install colorama SQLAlchemy

# İlk test
python main.py --example 1
```

### 2️⃣ Əsas Konseptləri Öyrənmə

```bash
# Model yaratma
python main.py --example 2

# CRUD əməliyyatları
python main.py --example 3
```

### 3️⃣ Qabaqcıl Mövzular

```bash
# Tranzaksiyalar
python main.py --example 4

# AI integration
python main.py --example 5
python main.py --example 6
```

### 4️⃣ Tam Demo

```bash
# Bütün mövzuları birləşdirən demo
python main.py --example 7
```

## ⚙️ Konfiqurasiya

### Environment Dəyişənləri (.env)

```bash
# .env.example faylını kopyalayın
cp .env.example .env

# Dəyişənləri redaktə edin (istəyə bağlı)
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=ai_lesson_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_password
SQLITE_DB_PATH=./ai_lesson.db
```

**Qeyd:** PostgreSQL istəyə bağlıdır. SQLite avtomatik işləyir.

## 🔧 Texniki Tələblər

- **Python**: 3.8+
- **Əsas paketlər**: SQLAlchemy, colorama
- **Database**: SQLite (avtomatik) və ya PostgreSQL (istəyə bağlı)


### Ümumi Problemlər

```bash
# Paket yoxdur xətası
pip install -r requirements.txt

# Virtual environment problemi
python -m venv .venv
source .venv/bin/activate

# Import xətası
cd ai-database-lesson  # Düzgün qovluqda olduğunuzdan əmin olun
```

### Database Problemləri

```bash
# SQLite faylı silin və yenidən yaradın
rm ai_lesson.db
python main.py --example 1
```

