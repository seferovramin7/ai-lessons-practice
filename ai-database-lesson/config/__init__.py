# Verilənlər bazası modulu daxilindəki əsas komponentlərin import edilməsi.
# Bu hissə həm konfiqurasiya, həm də sessiya idarəetməsi funksiyalarını bir araya gətirir.
from .database import (
    Base,                  # Modellər üçün əsas (parent) klas
    DatabaseConfig,        # Verilənlər bazası parametrlərini təyin edən struktur
    db_config,             # Mövcud verilənlər bazası tənzimləmələri
    get_postgres_session,  # PostgreSQL üçün bağlantı sessiyası yaradan funksiya
    get_sqlite_session,    # SQLite üçün bağlantı sessiyası yaradan funksiya
    init_postgres_db,      # PostgreSQL bazasını başladan və cədvəlləri quran funksiya
    init_sqlite_db         # SQLite bazasını başladan və cədvəlləri quran funksiya
)

# Paket səviyyəsində (package level) əlçatan olacaq elementlərin siyahısı.
# '__all__' siyahısı bu modul 'from ... import *' şəklində çağırıldıqda
# hansı obyektlərin xaricə ötürüləcəyini müəyyən edir.
__all__ = [
    'Base',
    'DatabaseConfig',
    'db_config',
    'get_postgres_session',
    'get_sqlite_session',
    'init_postgres_db',
    'init_sqlite_db'
]