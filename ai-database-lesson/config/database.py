"""
Database Configuration Module
Bu modul PostgreSQL və SQLite database bağlantılarını idarə edir
"""

# Lazımi kitabxanaların qoşulması:
# os: mühit dəyişənləri üçün, sqlalchemy: Verilənlər bazası ilə işləmək üçün ORM,
# dotenv: .env faylındakı gizli məlumatları (parol və s.) oxumaq üçün.
import os
from typing import Optional
from sqlalchemy import create_engine, Engine
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from sqlalchemy.pool import StaticPool
from dotenv import load_dotenv

# .env faylında saxlanılan bazaya giriş məlumatlarını sistemə yükləyir
load_dotenv()

# Bütün model siniflərimizin miras alacağı ana obyekt (cədvəllərin xəritəsini çıxarmaq üçün)
Base = declarative_base()

class DatabaseConfig:
    """Database konfiqurasiya sinfi: Bağlantı mühərriklərini və sessiyaları idarə edir"""

    def __init__(self):
        # Engine-lər və Session fabrikləri üçün ilkin boş dəyərlər (Singleton pattern-ə bənzər struktur)
        self.postgres_engine: Optional[Engine] = None
        self.sqlite_engine: Optional[Engine] = None
        self.postgres_session_factory: Optional[sessionmaker] = None
        self.sqlite_session_factory: Optional[sessionmaker] = None

    def get_postgres_url(self) -> str:
        """PostgreSQL üçün lazım olan giriş məlumatlarını birləşdirib tam URL formatına salır"""
        host = os.getenv('POSTGRES_HOST', 'localhost')
        port = os.getenv('POSTGRES_PORT', '5432')
        database = os.getenv('POSTGRES_DB', 'ai_lesson_db')
        username = os.getenv('POSTGRES_USER', 'postgres')
        password = os.getenv('POSTGRES_PASSWORD', 'password')

        return f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}"

    def get_sqlite_url(self) -> str:
        """Local fayl əsaslı SQLite bazası üçün yol (path) təyin edir"""
        db_path = os.getenv('SQLITE_DB_PATH', './ai_lesson.db')
        return f"sqlite:///{db_path}"

    def create_postgres_engine(self) -> Engine:
        """PostgreSQL ilə fiziki bağlantı quran 'Engine' obyektini yaradır və konfiqurasiya edir"""
        if not self.postgres_engine:
            url = self.get_postgres_url()
            self.postgres_engine = create_engine(
                url,
                echo=True,  # Terminalda icra olunan SQL kodlarını görmək üçün (debug rejimi)
                pool_size=10, # Eyni anda açıq qala biləcək maksimum bağlantı sayı
                max_overflow=20 # Pool dolduqda əlavə icazə verilən müvəqqəti bağlantı sayı
            )
        return self.postgres_engine

    def create_sqlite_engine(self) -> Engine:
        """SQLite üçün engine yaradır (yüngül və sürətli testlər üçün əlverişlidir)"""
        if not self.sqlite_engine:
            url = self.get_sqlite_url()
            self.sqlite_engine = create_engine(
                url,
                echo=True,
                poolclass=StaticPool, # SQLite yaddaşda işləyərkən bağlantını itirməmək üçün
                connect_args={"check_same_thread": False} # Multi-thread tətbiqlərdə SQLite xətalarının qarşısını almaq üçün
            )
        return self.sqlite_engine

    def get_postgres_session(self) -> Session:
        """Bazaya məlumat yazmaq/oxumaq üçün istifadə olunan aktiv bir 'Sessiya' (bağlantı kanalı) açır"""
        if not self.postgres_session_factory:
            engine = self.create_postgres_engine()
            self.postgres_session_factory = sessionmaker(bind=engine)

        return self.postgres_session_factory()

    def get_sqlite_session(self) -> Session:
        """SQLite üçün sessiya obyekti yaradır"""
        if not self.sqlite_session_factory:
            engine = self.create_sqlite_engine()
            self.sqlite_session_factory = sessionmaker(bind=engine)

        return self.sqlite_session_factory()

    def create_tables(self, engine: Engine):
        """Kod tərəfində yaradılmış Python modellərinə əsasən bazada real cədvəlləri yaradır"""
        Base.metadata.create_all(bind=engine)

    def drop_tables(self, engine: Engine):
        """Bazada olan bütün cədvəlləri tamamilə silir (adətən test məqsədləri üçün)"""
        Base.metadata.drop_all(bind=engine)

# Sinifdən bir nümunə yaradılır ki, tətbiqin hər yerində eyni obyektdən istifadə olunsun
db_config = DatabaseConfig()

# Aşağıdakı funksiyalar yuxarıdakı mürəkkəb klass metodlarını daha sadə şəkildə çağırmaq üçündür (Helper functions)

def get_postgres_session() -> Session:
    """PostgreSQL-ə qoşulmaq üçün ən qısa yol"""
    return db_config.get_postgres_session()

def get_sqlite_session() -> Session:
    """SQLite-ə qoşulmaq üçün ən qısa yol"""
    return db_config.get_sqlite_session()

def init_postgres_db():
    """PostgreSQL bazasını və cədvəllərini sıfırdan qurur (İlk işə salınma üçün)"""
    engine = db_config.create_postgres_engine()
    db_config.create_tables(engine)
    print("PostgreSQL database initialized!")

def init_sqlite_db():
    """SQLite bazasını və cədvəllərini sıfırdan qurur (İlk işə salınma üçün)"""
    engine = db_config.create_sqlite_engine()
    db_config.create_tables(engine)
    print("SQLite database initialized!")