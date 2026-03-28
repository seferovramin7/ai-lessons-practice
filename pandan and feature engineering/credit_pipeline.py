import pandas as pd
import numpy as np
import re


def generate_complex_dirty_data():
    """
    AI MƏNTİQİ:
    Real dünyada xam məlumatlar (Raw Data) həmişə qüsurludur. Süni intellekt modelinin
    performansı birbaşa ona verilən datanın keyfiyyətindən asılıdır (GIGO - Garbage In, Garbage Out).
    Texniki İzah:
    Burada biz Python 'dictionary' (lüğət) strukturundan istifadə edərək Pandas DataFrame (cədvəl)
    yaradırıq. np.nan - Numpy kitabxanasından gələn və 'Not a Number' (boşluq) mənasını verən obyektdir.
    """
    data = {
        'customer_id': ['C-001', 'C-002', 'C-003', 'C-004', 'C-005', 'C-006', 'C-007', 'C-008'],
        'age': [25, 45, 250, -5, np.nan, 50, 28, 35],
        'income': [45000, 80000, 120000, np.nan, 55000, 95000, 48000, 60000],
        'monthly_expenses': ['$1,200', '1500', '3,000 USD', '800', '1000', 'None', '$1,100', '1200'],
        'employment_type': ['Full-Time', ' full-time ', 'Self-Employed', 'PART_TIME', 'Part-time', 'Unemployed',
                            'Full-Time', np.nan],
        'requested_loan': [10000, 20000, 5000000, 15000, 12000, 25000, 10000, 18000]
    }
    return pd.DataFrame(data)


def clean_currency_string(val):
    """
    AI MƏNTİQİ: Neyron şəbəkələri mətn ("$1,200") yox, Tensorlar (rəqəm matrisləri) oxuyur.
    Texniki İzah: 're' (Regular Expression) kitabxanası mətn daxilində qəliz axtarışlar edir.
    re.sub(r'[^\d.]', '', str(val)) -> Mənası: Rəqəm (\d) və nöqtə (.) olmayan hər şeyi tap
    və heç nə ilə ('') əvəz et (yəni sil). Sonda qalan mətni float (kəsr rəqəm) tipinə çevirir.
    """
    if pd.isna(val) or val == 'None':
        return np.nan
    clean_val = re.sub(r'[^\d.]', '', str(val))
    return float(clean_val) if clean_val else np.nan


def data_preflight_pipeline():
    print("--- ADVANCED AI DATA PIPELINE BAŞLADI ---\n")

    # 0. Datanın yüklənməsi
    df = generate_complex_dirty_data()

    # --- MƏRHƏLƏ 1: MƏTNLƏRİN TƏMİZLƏNMƏSİ ---
    # Texniki İzah: .apply() metodu göstərilən funksiyanı (clean_currency_string)
    # sütunun hər bir sətri üçün ardıcıl olaraq (gizli bir 'for' dövrü kimi) işlədir.
    df['monthly_expenses'] = df['monthly_expenses'].apply(clean_currency_string)

    # Texniki İzah: .str obyekti Pandas-da mətn metodlarına çatmaq üçündür.
    # .strip() sözün sağ/solundakı boşluqları kəsir, .lower() isə kiçik hərfə çevirir.
    df['employment_type'] = df['employment_type'].str.strip().str.lower()

    # --- MƏRHƏLƏ 2: MƏNTİQİ XƏTALAR (LOGICAL CORRECTIONS) ---
    # AI Məntiqi: Klaviaturada səhvən 5 əvəzinə -5 yazılıb. Məlumatı silməmək üçün xilas edirik.
    # Texniki İzah: .abs() (absolute) Pandas sütunundakı bütün mənfi rəqəmləri müsbətə çevirir.
    df['age'] = df['age'].abs()

    # AI Məntiqi: Anomaliyaları (250 yaş) silmək əvəzinə onlara riyazi "tavan" (limit) qoyuruq (Maks 80).
    # Texniki İzah: .loc[şərt, sütun_adı] = yeni_dəyər. Bu, Pandas-da şərti ödəyən xanaları
    # tapıb, həmin xanalara birbaşa yeni dəyər mənimsətmək üçün ən sürətli və təhlükəsiz yoldur.
    df.loc[df['age'] > 80, 'age'] = 80

    # --- MƏRHƏLƏ 3: İMPUTASİYA (ÇATIŞMAYAN DƏYƏRLƏRİN DOLDURULMASI) ---
    # AI Məntiqi: Gəlir üçün Orta (Mean) yox, Median istifadə edirik ki, ekstremal maaşlar balansı pozmasın.
    # Texniki İzah: .fillna() metodu sütundakı bütün NaN (boş) xanaları daxilindəki rəqəmlə doldurur.
    df['age'] = df['age'].fillna(df['age'].median())
    df['income'] = df['income'].fillna(df['income'].median())
    df['monthly_expenses'] = df['monthly_expenses'].fillna(df['monthly_expenses'].median())

    # Texniki İzah: .mode() ən çox təkrar olunan dəyəri (kateqoriyanı) qaytarır.
    # O, bir Series (siyahı) qaytardığı üçün [0] yazaraq siyahının ilk elementini seçirik.
    most_frequent_job = df['employment_type'].mode()[0]
    df['employment_type'] = df['employment_type'].fillna(most_frequent_job)

    # --- MƏRHƏLƏ 4: Z-SCORE İLƏ ANOMALİYALARIN SİLİNMƏSİ ---
    # AI Məntiqi: 5 Milyon kredit istəyən şəxs modelin öyrənmə əyrisini (Cost Function) məhv edər.
    # Texniki İzah: Bütün sütunla riyazi əməliyyat aparırıq. (Dəyər - Ortalama) / Standart kənarlaşma.
    z_scores_loan = (df['requested_loan'] - df['requested_loan'].mean()) / df['requested_loan'].std()

    # Texniki İzah: Şərti ödəyən sətirləri saxlayıb .copy() vasitəsilə DataFrame-in təmiz və
    # yaddaşdan izolyasiya olunmuş yeni kopyasını yaradırıq (SettingWithCopyWarning xətasından qorunmaq üçün).
    df = df[(z_scores_loan > -3) & (z_scores_loan < 3)].copy()

    # --- MƏRHƏLƏ 5: FEATURE ENGINEERING (XÜSUSİYYƏT MÜHƏNDİSLİYİ) ---
    # AI Məntiqi: Biz modelə "sərbəst pul" və "ödəmə gücü" kimi daha yüksək səviyyəli riyazi ipucları veririk.
    # Texniki İzah: İki fərqli Pandas sütununu (+, -, *, /) operatorları ilə birbaşa əməliyyata
    # salaraq tamamilə yeni sütun yaradırıq. Bu proses vektorlaşdırılmış (vectorized) olduğu üçün çox sürətlidir.
    df['disposable_income'] = df['income'] - (df['monthly_expenses'] * 12)
    df['loan_affordability_index'] = df['requested_loan'] / df['disposable_income']

    # --- MƏRHƏLƏ 6: ENCODING (MƏTNİN RƏQƏMƏ ÇEVRİLMƏSİ - ONE HOT ENCODING) ---
    # AI Məntiqi: Neyron şəbəkələri mətnləri oxuya bilməz. Mətnləri Var/Yox (1/0) məntiqinə çeviririk.
    # Texniki İzah: pd.get_dummies() funksiyası göstərilən kateqorik sütundakı hər bir unikal söz üçün
    # yeni bir sütun yaradır. 'drop_first=True' isə Korrelyasiya Tələsinin (Dummy Variable Trap) qarşısını alır.
    df = pd.get_dummies(df, columns=['employment_type'], drop_first=True, dtype=int)

    # --- MƏRHƏLƏ 7: SCALING (MİQYASLANMA VƏ YA NORMALİZASİYA) ---
    # AI Məntiqi: Maaş (50,000) və Yaş (30) miqyas fərqinə görə modelə fərqli təsir etməsin deyə hamısını 0-1 arasına salırıq.
    # Texniki İzah: Min-Max düsturu tətbiq edilir. Python "for" dövrü ilə seçilmiş sütunları gəzir,
    # .min() və .max() funksiyaları ilə tavan/taban dəyərləri tapıb sütunun özünə mənimsədir.
    cols_to_scale = ['age', 'income', 'monthly_expenses', 'requested_loan', 'disposable_income',
                     'loan_affordability_index']

    for col in cols_to_scale:
        min_val = df[col].min()
        max_val = df[col].max()
        if max_val != min_val:  # Sıfıra bölünmə (ZeroDivisionError) xətasından qorunmaq üçün şərt.
            df[col] = (df[col] - min_val) / (max_val - min_val)

    # Texniki İzah: .drop(columns=[...]) DataFrame-dən lazımsız sütunları tamamilə silir.
    # df = df.drop(columns=['customer_id'])

    print("YEKUN NƏTİCƏ: Modelin təliminə (Training) tam hazır, təmiz, rəqəmsal və miqyaslanmış matris:\n")
    print(df)
    print("\n--- PIPELINE UĞURLA BİTDİ ---")


# Texniki İzah: Bu sətir skriptin başqa fayldan import olunanda yox,
# birbaşa özü işlədiləndə icra olunmasını təmin edən standart Python konvensiyasıdır.
if __name__ == "__main__":
    data_preflight_pipeline()