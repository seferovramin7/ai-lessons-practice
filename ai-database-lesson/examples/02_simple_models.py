"""
Nümunə 2: Sadə Model Yaratma
Bu nümunə ən sadə şəkildə SQLAlchemy model yaratmağı göstərir
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.database import get_sqlite_session, Base
from colorama import init, Fore, Style
from sqlalchemy import Column, Integer, String, DateTime, Boolean
from datetime import datetime

# Rəngli çıxış üçün
init()

def print_section(title: str):
    """Bölmə başlığı"""
    print(f"\n{Fore.CYAN}{'='*40}")
    print(f"{title}")
    print(f"{'='*40}{Style.RESET_ALL}")

# Sadə User modeli
class SimpleUser(Base):
    """Sadə istifadəçi modeli"""
    __tablename__ = 'simple_users'
    
    # Sadə sütunlar
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __str__(self):
        return f"{self.name} ({self.email})"

def demonstrate_simple_model():
    """Sadə model nümunəsi"""
    print_section("SADƏ MODEL YARATMA")
    
    print(f"{Fore.GREEN}1. Model sinfi yaradıldı:{Style.RESET_ALL}")
    print(f"   ✓ SimpleUser modeli")
    print(f"   ✓ 5 sadə sütun: id, name, email, is_active, created_at")
    
    print(f"\n{Fore.GREEN}2. Model obyekti yaradırıq:{Style.RESET_ALL}")
    
    # Sadə obyekt yaratma
    user = SimpleUser(
        name="Əli Məmmədov",
        email="ali@example.com"
    )
    
    print(f"   ✓ İstifadəçi yaradıldı: {user}")
    print(f"   ✓ Ad: {user.name}")
    print(f"   ✓ Email: {user.email}")
    print(f"   ✓ Aktiv: {user.is_active}")

def demonstrate_database_creation():
    """Database cədvəl yaratma"""
    print_section("DATABASE CƏDVƏL YARATMA")
    
    print(f"{Fore.GREEN}Database cədvəlləri yaradılır...{Style.RESET_ALL}")
    
    try:
        # Database session
        session = get_sqlite_session()
        
        # Cədvəlləri yarat
        Base.metadata.create_all(bind=session.bind)
        
        print(f"   ✓ 'simple_users' cədvəli yaradıldı")
        print(f"   ✓ Database hazırdır")
        
        session.close()
        
    except Exception as e:
        print(f"   ✗ Xəta: {e}")

def demonstrate_simple_save():
    """Sadə məlumat saxlama"""
    print_section("MƏLUMAT SAXLAMA")
    
    print(f"{Fore.GREEN}İstifadəçi məlumatı saxlanır...{Style.RESET_ALL}")
    
    try:
        session = get_sqlite_session()
        
        # Yeni istifadəçi
        user = SimpleUser(
            name="Leyla Əliyeva", 
            email="leyla@example.com"
        )
        
        # Database-ə əlavə et
        session.add(user)
        session.commit()
        
        print(f"   ✓ İstifadəçi saxlandı: {user}")
        print(f"   ✓ ID: {user.id}")
        print(f"   ✓ Yaradılma vaxtı: {user.created_at}")
        
        session.close()
        
    except Exception as e:
        print(f"   ✗ Xəta: {e}")

def demonstrate_simple_read():
    """Sadə məlumat oxuma"""
    print_section("MƏLUMAT OXUMA")
    
    print(f"{Fore.GREEN}İstifadəçilər oxunur...{Style.RESET_ALL}")
    
    try:
        session = get_sqlite_session()
        
        # Bütün istifadəçiləri oxu
        users = session.query(SimpleUser).all()
        
        print(f"   ✓ {len(users)} istifadəçi tapıldı:")
        
        for user in users:
            print(f"     - {user.name} ({user.email}) - ID: {user.id}")
        
        session.close()
        
    except Exception as e:
        print(f"   ✗ Xəta: {e}")

def main():
    """Əsas funksiya"""
    print(f"{Fore.YELLOW}{'*'*50}")
    print(f"AI DERSİ - SADƏ MODEL YARATMA")
    print(f"{'*'*50}{Style.RESET_ALL}")
    
    # Model nümunəsi
    demonstrate_simple_model()
    
    # Database yaratma
    demonstrate_database_creation()
    
    # Məlumat saxlama
    demonstrate_simple_save()
    
    # Məlumat oxuma
    demonstrate_simple_read()
    
    print(f"\n{Fore.YELLOW}{'*'*50}")
    print(f"NÜMUNƏ TAMAMLANDI!")
    print(f"{'*'*50}{Style.RESET_ALL}")
    
    print(f"\n{Fore.BLUE}Nə öyrəndik:")
    print(f"✓ Sadə SQLAlchemy model yaratmaq")
    print(f"✓ Database cədvəli yaratmaq")
    print(f"✓ Məlumat saxlamaq")
    print(f"✓ Məlumat oxumaq")
    print(f"\n{Fore.GREEN}Növbəti addım: Nümunə 3 - Sadə CRUD{Style.RESET_ALL}")

if __name__ == "__main__":
    main()