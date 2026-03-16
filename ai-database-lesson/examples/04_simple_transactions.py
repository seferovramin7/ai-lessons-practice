"""
Nümunə 4: Sadə Tranzaksiyalar
Bu nümunə ən sadə şəkildə database tranzaksiyalarını göstərir
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.database import get_sqlite_session, Base
from colorama import init, Fore, Style
from sqlalchemy import Column, Integer, String, Float

# Rəngli çıxış üçün
init()

def print_section(title: str):
    """Bölmə başlığı"""
    print(f"\n{Fore.CYAN}{'='*40}")
    print(f"{title}")
    print(f"{'='*40}{Style.RESET_ALL}")

# Sadə Bank Account modeli
class BankAccount(Base):
    """Sadə bank hesabı modeli"""
    __tablename__ = 'bank_accounts'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    balance = Column(Float, default=0.0)
    
    def __str__(self):
        return f"{self.name}: {self.balance} AZN"

def setup_database():
    """Database hazırlığı"""
    session = get_sqlite_session()
    Base.metadata.create_all(bind=session.bind)
    session.close()

def demonstrate_commit():
    """COMMIT nümunəsi - dəyişiklikləri saxla"""
    print_section("COMMIT - DƏYİŞİKLİKLƏRİ SAXLA")
    
    print(f"{Fore.GREEN}Yeni hesab yaradırıq və COMMIT edirik...{Style.RESET_ALL}")
    
    session = get_sqlite_session()
    
    try:
        # Yeni hesab yarat
        account = BankAccount(name="Əli Məmmədov", balance=1000.0)
        session.add(account)
        
        print(f"   1. Hesab yaradıldı: {account}")
        print(f"   2. Hələ database-ə saxlanmayıb...")
        
        # COMMIT et - saxla
        session.commit()
        print(f"   3. ✅ COMMIT edildi - hesab saxlandı!")
        
        # Yoxla
        saved_account = session.query(BankAccount).filter(BankAccount.name == "Əli Məmmədov").first()
        if saved_account:
            print(f"   4. ✅ Hesab database-də tapıldı: {saved_account}")
        
    except Exception as e:
        session.rollback()
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def demonstrate_rollback():
    """ROLLBACK nümunəsi - dəyişiklikləri geri al"""
    print_section("ROLLBACK - DƏYİŞİKLİKLƏRİ GERİ AL")
    
    print(f"{Fore.RED}Səhv əməliyyat edib ROLLBACK edirik...{Style.RESET_ALL}")
    
    session = get_sqlite_session()
    
    try:
        # Mövcud hesabı tap
        account = session.query(BankAccount).filter(BankAccount.name == "Əli Məmmədov").first()
        if not account:
            print(f"   ✗ Hesab tapılmadı")
            return
            
        print(f"   1. Cari hesab: {account}")
        
        # Səhv əməliyyat - mənfi balans
        old_balance = account.balance
        account.balance = -500.0  # Səhv!
        
        print(f"   2. Səhv dəyişiklik: {account}")
        print(f"   3. Bu səhvdir - mənfi balans olmaz!")
        
        # ROLLBACK et - geri al
        session.rollback()
        print(f"   4. ✅ ROLLBACK edildi - dəyişikliklər geri alındı!")
        
        # Yoxla
        session.refresh(account)
        print(f"   5. ✅ Hesab köhnə halına qayıtdı: {account}")
        
    except Exception as e:
        session.rollback()
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def demonstrate_money_transfer():
    """Pul köçürməsi - praktiki nümunə"""
    print_section("PUL KÖÇÜRMƏSI")
    
    print(f"{Fore.YELLOW}İki hesab arasında pul köçürürük...{Style.RESET_ALL}")
    
    session = get_sqlite_session()
    
    try:
        # İkinci hesab yarat
        account2 = BankAccount(name="Leyla Əliyeva", balance=500.0)
        session.add(account2)
        session.commit()
        
        # Hesabları tap
        ali = session.query(BankAccount).filter(BankAccount.name == "Əli Məmmədov").first()
        leyla = session.query(BankAccount).filter(BankAccount.name == "Leyla Əliyeva").first()
        
        print(f"   📊 Başlanğıc vəziyyət:")
        print(f"     - {ali}")
        print(f"     - {leyla}")
        
        # Pul köçür (200 AZN)
        transfer_amount = 200.0
        print(f"\n   💰 {transfer_amount} AZN köçürülür: Əli → Leyla")
        
        # Tranzaksiya
        if ali.balance >= transfer_amount:
            ali.balance -= transfer_amount    # Çıxarış
            leyla.balance += transfer_amount  # Əlavə
            
            session.commit()  # Hər ikisini birlikdə saxla
            print(f"   ✅ Köçürmə uğurlu!")
        else:
            session.rollback()  # Heç birini saxlama
            print(f"   ❌ Kifayət qədər pul yoxdur!")
        
        print(f"\n   📊 Son vəziyyət:")
        print(f"     - {ali}")
        print(f"     - {leyla}")
        
    except Exception as e:
        session.rollback()
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def demonstrate_atomicity():
    """Atomicity - hamısı və ya heç biri"""
    print_section("ATOMİCİTY - HAMISI VƏ YA HEÇ BİRİ")
    
    print(f"{Fore.MAGENTA}Atomicity prinsipini göstəririk...{Style.RESET_ALL}")
    
    session = get_sqlite_session()
    
    try:
        # Hesabları tap
        ali = session.query(BankAccount).filter(BankAccount.name == "Əli Məmmədov").first()
        leyla = session.query(BankAccount).filter(BankAccount.name == "Leyla Əliyeva").first()
        
        print(f"   📊 Cari vəziyyət:")
        print(f"     - {ali}")
        print(f"     - {leyla}")
        
        # Çox böyük məbləğ köçürməyə çalış
        big_amount = 2000.0
        print(f"\n   💰 {big_amount} AZN köçürməyə çalışırıq...")
        
        if ali.balance >= big_amount:
            # Hər iki dəyişiklik
            ali.balance -= big_amount
            leyla.balance += big_amount
            session.commit()
            print(f"   ✅ Hər iki dəyişiklik saxlandı")
        else:
            # Heç bir dəyişiklik
            session.rollback()
            print(f"   ❌ Kifayət qədər pul yox - HEÇ BİR dəyişiklik edilmədi!")
            print(f"   ℹ️  Bu atomicity prinsipdir: hamısı və ya heç biri")
        
        print(f"\n   📊 Son vəziyyət (dəyişmədi):")
        print(f"     - {ali}")
        print(f"     - {leyla}")
        
    except Exception as e:
        session.rollback()
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def main():
    """Əsas funksiya"""
    print(f"{Fore.YELLOW}{'*'*50}")
    print(f"AI DERSİ - SADƏ TRANZAKSİYALAR")
    print(f"{'*'*50}{Style.RESET_ALL}")
    
    # Database hazırlığı
    setup_database()
    
    # COMMIT nümunəsi
    demonstrate_commit()
    
    # ROLLBACK nümunəsi
    demonstrate_rollback()
    
    # Pul köçürməsi
    demonstrate_money_transfer()
    
    # Atomicity
    demonstrate_atomicity()
    
    print(f"\n{Fore.YELLOW}{'*'*50}")
    print(f"NÜMUNƏ TAMAMLANDI!")
    print(f"{'*'*50}{Style.RESET_ALL}")
    
    print(f"\n{Fore.BLUE}Tranzaksiya konseptləri öyrəndiniz:")
    print(f"✓ COMMIT - Dəyişiklikləri saxla")
    print(f"✓ ROLLBACK - Dəyişiklikləri geri al")
    print(f"✓ Atomicity - Hamısı və ya heç biri")
    print(f"✓ Pul köçürməsi praktikası")
    print(f"\n{Fore.GREEN}Növbəti addım: Nümunə 5 - Chat yaddaşı{Style.RESET_ALL}")

if __name__ == "__main__":
    main()