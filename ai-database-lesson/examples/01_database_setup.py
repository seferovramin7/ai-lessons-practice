"""
Nümunə 1: Database Setup və Engine yaratma
Bu nümunə ən sadə şəkildə database bağlantısını göstərir
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.database import get_sqlite_session
from colorama import init, Fore, Style
from sqlalchemy import text

# Rəngli çıxış üçün
init()

def print_section(title: str):
    """Bölmə başlığı yazdırır"""
    print(f"\n{Fore.CYAN}{'='*40}")
    print(f"{title}")
    print(f"{'='*40}{Style.RESET_ALL}")

def demonstrate_simple_connection():
    """Sadə database bağlantısı"""
    print_section("SADƏ DATABASE BAĞLANTISI")
    
    print(f"{Fore.GREEN}SQLite database-ə bağlanırıq...{Style.RESET_ALL}")
    
    try:
        # Database session yaradırıq
        session = get_sqlite_session()
        print(f"   ✓ Database bağlantısı uğurlu!")
        print(f"   ✓ Database faylı: ai_lesson.db")
        
        # Sadə test sorğusu
        result = session.execute(text("SELECT 'Salam Dünya!' as message"))
        message = result.fetchone()[0]
        print(f"   ✓ Test mesajı: {message}")
        
        # Bağlantını bağla
        session.close()
        print(f"   ✓ Bağlantı bağlandı")
        
    except Exception as e:
        print(f"   ✗ Xəta: {e}")

def demonstrate_database_info():
    """Database məlumatları"""
    print_section("DATABASE MƏLUMATLARI")
    
    print(f"{Fore.GREEN}Database məlumatları yoxlanılır...{Style.RESET_ALL}")
    
    try:
        session = get_sqlite_session()
        
        # Database versiyası
        result = session.execute(text("SELECT sqlite_version()"))
        version = result.fetchone()[0]
        print(f"   ✓ SQLite versiyası: {version}")
        
        # Database faylı yeri
        result = session.execute(text("PRAGMA database_list"))
        db_info = result.fetchone()
        print(f"   ✓ Database faylı: {db_info[2] if db_info else 'memory'}")
        
        session.close()
        
    except Exception as e:
        print(f"   ✗ Xəta: {e}")

def demonstrate_simple_table():
    """Sadə cədvəl yaratma və test"""
    print_section("SADƏ CƏDVƏL TESTİ")
    
    print(f"{Fore.GREEN}Test cədvəli yaradılır...{Style.RESET_ALL}")
    
    try:
        session = get_sqlite_session()
        
        # Sadə cədvəl yarat
        session.execute(text("""
            CREATE TABLE IF NOT EXISTS test_table (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                message TEXT
            )
        """))
        print(f"   ✓ 'test_table' cədvəli yaradıldı")
        
        # Test məlumatı əlavə et
        session.execute(text("""
            INSERT OR REPLACE INTO test_table (id, name, message) 
            VALUES (1, 'Test İstifadəçi', 'Bu test mesajıdır')
        """))
        session.commit()
        print(f"   ✓ Test məlumatı əlavə edildi")
        
        # Məlumatı oxu
        result = session.execute(text("SELECT * FROM test_table WHERE id = 1"))
        row = result.fetchone()
        if row:
            print(f"   ✓ Məlumat oxundu: ID={row[0]}, Ad={row[1]}, Mesaj={row[2]}")
        
        session.close()
        
    except Exception as e:
        print(f"   ✗ Xəta: {e}")

def main():
    """Əsas funksiya"""
    print(f"{Fore.YELLOW}{'*'*50}")
    print(f"AI DERSİ - SADƏ DATABASE BAŞLANĞICI")
    print(f"{'*'*50}{Style.RESET_ALL}")
    
    # Sadə bağlantı testi
    demonstrate_simple_connection()
    
    # Database məlumatları
    demonstrate_database_info()
    
    # Sadə cədvəl testi
    demonstrate_simple_table()
    
    print(f"\n{Fore.YELLOW}{'*'*50}")
    print(f"NÜMUNƏ TAMAMLANDI!")
    print(f"{'*'*50}{Style.RESET_ALL}")
    
    print(f"\n{Fore.BLUE}Nə öyrəndik:")
    print(f"✓ Database bağlantısı necə qurulur")
    print(f"✓ SQLite necə istifadə olunur") 
    print(f"✓ Sadə SQL sorğusu necə işləyir")
    print(f"✓ Cədvəl yaratmaq və məlumat əlavə etmək")
    print(f"\n{Fore.GREEN}Növbəti addım: Nümunə 2 - Sadə modellər{Style.RESET_ALL}")

if __name__ == "__main__":
    main()