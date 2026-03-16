"""
Nümunə 3: Sadə CRUD Əməliyyatları
Bu nümunə ən sadə şəkildə Create, Read, Update, Delete əməliyyatlarını göstərir
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.database import get_sqlite_session, Base
from colorama import init, Fore, Style
from sqlalchemy import Column, Integer, String, Boolean
from datetime import datetime

# Rəngli çıxış üçün
init()

def print_section(title: str):
    """Bölmə başlığı"""
    print(f"\n{Fore.CYAN}{'='*40}")
    print(f"{title}")
    print(f"{'='*40}{Style.RESET_ALL}")

# Sadə Student modeli
class Student(Base):
    """Sadə tələbə modeli"""
    __tablename__ = 'students'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True)
    is_active = Column(Boolean, default=True)
    
    def __str__(self):
        return f"{self.name} ({self.email})"

def setup_database():
    """Database hazırlığı"""
    session = get_sqlite_session()
    Base.metadata.create_all(bind=session.bind)
    session.close()

def demonstrate_create():
    """CREATE - Yaratma əməliyyatı"""
    print_section("CREATE - YARATMA")
    
    print(f"{Fore.GREEN}Yeni tələbələr yaradılır...{Style.RESET_ALL}")
    
    session = get_sqlite_session()
    
    try:
        # 1. Tələbə yaradırıq
        student1 = Student(name="Əli Həsənov", email="ali@student.com")
        session.add(student1)
        session.commit()
        print(f"   ✓ Yaradıldı: {student1} - ID: {student1.id}")
        
        # 2. Tələbə yaradırıq
        student2 = Student(name="Leyla Məmmədova", email="leyla@student.com")
        session.add(student2)
        session.commit()
        print(f"   ✓ Yaradıldı: {student2} - ID: {student2.id}")
        
        # 3. Tələbə yaradırıq
        student3 = Student(name="Rəşad Quliyev", email="reshad@student.com")
        session.add(student3)
        session.commit()
        print(f"   ✓ Yaradıldı: {student3} - ID: {student3.id}")
        
    except Exception as e:
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def demonstrate_read():
    """READ - Oxuma əməliyyatı"""
    print_section("READ - OXUMA")
    
    print(f"{Fore.GREEN}Tələbələr oxunur...{Style.RESET_ALL}")
    
    session = get_sqlite_session()
    
    try:
        # Bütün tələbələri oxu
        students = session.query(Student).all()
        print(f"   ✓ {len(students)} tələbə tapıldı:")
        
        for student in students:
            status = "Aktiv" if student.is_active else "Deaktiv"
            print(f"     ID {student.id}: {student.name} ({student.email}) - {status}")
        
        print(f"\n{Fore.GREEN}Konkret tələbə axtarışı...{Style.RESET_ALL}")
        
        # ID ilə tap
        student = session.query(Student).filter(Student.id == 1).first()
        if student:
            print(f"   ✓ ID 1: {student}")
        
        # Email ilə tap
        student = session.query(Student).filter(Student.email == "leyla@student.com").first()
        if student:
            print(f"   ✓ Email ilə tapıldı: {student}")
            
    except Exception as e:
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def demonstrate_update():
    """UPDATE - Yeniləmə əməliyyatı"""
    print_section("UPDATE - YENİLƏMƏ")
    
    print(f"{Fore.GREEN}Tələbə məlumatları yenilənir...{Style.RESET_ALL}")
    
    session = get_sqlite_session()
    
    try:
        # Tələbəni tap
        student = session.query(Student).filter(Student.id == 1).first()
        
        if student:
            print(f"   Köhnə məlumat: {student}")
            
            # Məlumatı yenilə
            student.name = "Əli Həsənov (Yeniləndi)"
            student.email = "ali.updated@student.com"
            session.commit()
            
            print(f"   ✓ Yeni məlumat: {student}")
        else:
            print(f"   ✗ Tələbə tapılmadı")
            
    except Exception as e:
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def demonstrate_delete():
    """DELETE - Silmə əməliyyatı"""
    print_section("DELETE - SİLMƏ")
    
    print(f"{Fore.GREEN}Tələbə silinir...{Style.RESET_ALL}")
    
    session = get_sqlite_session()
    
    try:
        # Silinəcək tələbəni tap
        student = session.query(Student).filter(Student.id == 3).first()
        
        if student:
            print(f"   Silinəcək: {student}")
            
            # Sil
            session.delete(student)
            session.commit()
            
            print(f"   ✓ Tələbə silindi")
            
            # Yoxla
            remaining = session.query(Student).count()
            print(f"   ✓ Qalan tələbə sayı: {remaining}")
        else:
            print(f"   ✗ Silinəcək tələbə tapılmadı")
            
    except Exception as e:
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def show_final_state():
    """Son vəziyyəti göstər"""
    print_section("SON VƏZİYYƏT")
    
    print(f"{Fore.GREEN}Database-dəki son vəziyyət...{Style.RESET_ALL}")
    
    session = get_sqlite_session()
    
    try:
        students = session.query(Student).all()
        print(f"   ✓ Ümumi tələbə sayı: {len(students)}")
        
        for student in students:
            print(f"     ID {student.id}: {student.name} ({student.email})")
            
    except Exception as e:
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def main():
    """Əsas funksiya"""
    print(f"{Fore.YELLOW}{'*'*50}")
    print(f"AI DERSİ - SADƏ CRUD ƏMƏLİYYATLARI")
    print(f"{'*'*50}{Style.RESET_ALL}")
    
    # Database hazırlığı
    setup_database()
    
    # CREATE - Yaratma
    demonstrate_create()
    
    # READ - Oxuma
    demonstrate_read()
    
    # UPDATE - Yeniləmə
    demonstrate_update()
    
    # DELETE - Silmə
    demonstrate_delete()
    
    # Son vəziyyət
    show_final_state()
    
    print(f"\n{Fore.YELLOW}{'*'*50}")
    print(f"NÜMUNƏ TAMAMLANDI!")
    print(f"{'*'*50}{Style.RESET_ALL}")
    
    print(f"\n{Fore.BLUE}CRUD əməliyyatları öyrəndiniz:")
    print(f"✓ CREATE - Yeni məlumat yaratmaq")
    print(f"✓ READ   - Məlumat oxumaq və axtarmaq")
    print(f"✓ UPDATE - Mövcud məlumatı yeniləmək")
    print(f"✓ DELETE - Məlumatı silmək")
    print(f"\n{Fore.GREEN}Növbəti addım: Nümunə 4 - Sadə əlaqələr{Style.RESET_ALL}")

if __name__ == "__main__":
    main()