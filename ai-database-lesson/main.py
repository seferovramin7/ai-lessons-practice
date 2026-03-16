#!/usr/bin/env python3
"""
AI Database Lesson - Main Entry Point
Bu fayl bütün nümunələri işə salmaq üçün əsas giriş nöqtəsidir
"""

import os
import sys
import argparse
from colorama import init, Fore, Style

# Colorama initialize
init()

def print_banner():
    """Proyekt banner-ini göstərir"""
    banner = f"""
{Fore.CYAN}{'='*70}
    🤖 AI DERSİ - DATABASE VƏ SQLALCHEMY
    PostgreSQL, SQLite, ORM, CRUD, Transactions, LLM Integration
{'='*70}{Style.RESET_ALL}
    """
    print(banner)

def print_menu():
    """Əsas menyu"""
    menu = f"""
{Fore.GREEN}Mövcud nümunələr:{Style.RESET_ALL}

{Fore.CYAN}=== MÖVCUD NÜMUNƏLƏR ==={Style.RESET_ALL}
{Fore.YELLOW}1.{Style.RESET_ALL} Sadə Database Bağlantısı
{Fore.YELLOW}2.{Style.RESET_ALL} Sadə Model Yaratma
{Fore.YELLOW}3.{Style.RESET_ALL} Sadə CRUD Əməliyyatları
{Fore.YELLOW}4.{Style.RESET_ALL} Sadə Tranzaksiyalar
{Fore.YELLOW}5.{Style.RESET_ALL} Sadə Chat Yaddaşı
{Fore.YELLOW}6.{Style.RESET_ALL} Sadə AI Data Pipeline
{Fore.YELLOW}7.{Style.RESET_ALL} Sadə Tam Demo

{Fore.CYAN}=== TOPLU SEÇIMLƏR ==={Style.RESET_ALL}
{Fore.YELLOW}8.{Style.RESET_ALL} Sadə nümunələri işə sal (1-7)
{Fore.YELLOW}9.{Style.RESET_ALL} Bütün sadə nümunələri işə sal (1-7)
{Fore.YELLOW}0.{Style.RESET_ALL} Çıxış

{Fore.BLUE}Seçiminizi edin (0-9):{Style.RESET_ALL} """
    
    return input(menu)

def run_example(example_num: int):
    """Müəyyən nümunəni işə salır"""
    examples = {
        # Sadə nümunələr (hamısı işləyir)
        1: "examples/01_database_setup.py",
        2: "examples/02_simple_models.py",
        3: "examples/03_simple_crud.py",
        4: "examples/04_simple_transactions.py",
        5: "examples/05_simple_chat_memory.py",
        6: "examples/06_simple_ai_data.py",
        7: "examples/07_simple_complete_demo.py"
    }
    
    if example_num in examples:
        example_file = examples[example_num]
        
        if os.path.exists(example_file):
            print(f"\n{Fore.GREEN}🚀 {example_file} işə salınır...{Style.RESET_ALL}\n")
            
            # Python subprocess ilə işə sal
            import subprocess
            result = subprocess.run([sys.executable, example_file], capture_output=False)
            
            if result.returncode == 0:
                print(f"\n{Fore.GREEN}✅ Nümunə uğurla tamamlandı!{Style.RESET_ALL}")
            else:
                print(f"\n{Fore.RED}❌ Nümunədə xəta baş verdi!{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}❌ Fayl tapılmadı: {example_file}{Style.RESET_ALL}")
    else:
        print(f"{Fore.RED}❌ Yanlış seçim: {example_num}{Style.RESET_ALL}")

def run_simple_examples():
    """Sadə nümunələri işə salır"""
    print(f"\n{Fore.CYAN}🚀 Sadə nümunələr işə salınır (Başlanğıc səviyyə)...{Style.RESET_ALL}\n")
    
    for i in range(1, 8):  # 1-7 arası sadə nümunələr
        print(f"\n{Fore.YELLOW}{'='*50}")
        print(f"SADƏ NÜMUNƏ {i} BAŞLAYIR")
        print(f"{'='*50}{Style.RESET_ALL}")
        
        run_example(i)
        
        if i < 7:
            print(f"\n{Fore.BLUE}3 saniyə sonra növbəti nümunə başlayacaq...{Style.RESET_ALL}")
            import time
            time.sleep(3)
    
    print(f"\n{Fore.GREEN}🎉 Sadə nümunələr tamamlandı!{Style.RESET_ALL}")

def run_all_examples():
    """Bütün sadə nümunələri ardıcıl işə salır"""
    print(f"\n{Fore.CYAN}🚀 Bütün sadə nümunələr ardıcıl işə salınır...{Style.RESET_ALL}\n")
    
    for i in range(1, 8):  # 1-7 arası sadə nümunələr
        print(f"\n{Fore.YELLOW}{'='*50}")
        print(f"NÜMUNƏ {i} BAŞLAYIR")
        print(f"{'='*50}{Style.RESET_ALL}")
        
        run_example(i)
        
        if i < 7:  # Son nümunədən sonra gözləmə
            try:
                input(f"\n{Fore.BLUE}Növbəti nümunəyə keçmək üçün Enter basın...{Style.RESET_ALL}")
            except EOFError:
                # Əgər background-da işləyirsə, avtomatik davam et
                print(f"\n{Fore.BLUE}Avtomatik növbəti nümunəyə keçilir...{Style.RESET_ALL}")
                import time
                time.sleep(2)
    
    print(f"\n{Fore.GREEN}🎉 Bütün sadə nümunələr tamamlandı!{Style.RESET_ALL}")

def check_requirements():
    """Lazımı paketlərin quraşdırılıb-quraşdırılmadığını yoxlayır"""
    required_packages = {
        'sqlalchemy': 'sqlalchemy',
        'psycopg2-binary': 'psycopg2', 
        'python-dotenv': 'dotenv',
        'colorama': 'colorama',
        'faker': 'faker',
        'tiktoken': 'tiktoken'
    }
    
    missing_packages = []
    
    for package_name, import_name in required_packages.items():
        try:
            __import__(import_name)
        except ImportError:
            missing_packages.append(package_name)
    
    if missing_packages:
        print(f"{Fore.RED}❌ Aşağıdakı paketlər quraşdırılmayıb:{Style.RESET_ALL}")
        for package in missing_packages:
            print(f"   - {package}")
        
        print(f"\n{Fore.YELLOW}Quraşdırmaq üçün:{Style.RESET_ALL}")
        print(f"pip install {' '.join(missing_packages)}")
        print(f"\n{Fore.YELLOW}və ya:{Style.RESET_ALL}")
        print(f"pip install -r requirements.txt")
        
        return False
    
    return True

def show_info():
    """Proyekt haqqında məlumat"""
    info = f"""
{Fore.CYAN}📖 PROYEKT HAQQINDA{Style.RESET_ALL}

Bu proyekt AI dərsi üçün hazırlanmış geniş database və SQLAlchemy 
öyrənmə materialıdır. Aşağıdakı mövzuları əhatə edir:

{Fore.GREEN}🔹 Database Əsasları:{Style.RESET_ALL} PostgreSQL, SQLite, psycopg2
{Fore.GREEN}🔹 ORM:{Style.RESET_ALL} SQLAlchemy, Declarative Base, Model yaratma
{Fore.GREEN}🔹 CRUD:{Style.RESET_ALL} Create, Read, Update, Delete əməliyyatları
{Fore.GREEN}🔹 Transactions:{Style.RESET_ALL} ACID prinsipləri, Commit, Rollback
{Fore.GREEN}🔹 LLM Integration:{Style.RESET_ALL} Context Management, Token optimization
{Fore.GREEN}🔹 AI Pipelines:{Style.RESET_ALL} Data pipelines, Rate limiting, RLHF

{Fore.BLUE}📁 Proyekt strukturu:{Style.RESET_ALL}
- config/     : Database konfiqurasiyası
- models/     : SQLAlchemy modelləri  
- services/   : CRUD və biznes məntiq
- examples/   : Praktiki nümunələr
- docs/       : Sənədləşdirmə

{Fore.BLUE}🚀 Başlamaq üçün:{Style.RESET_ALL}
1. requirements.txt quraşdırın
2. .env.example-i .env olaraq kopyalayın
3. Nümunələri işə salın

{Fore.BLUE}📚 Ətraflı məlumat:{Style.RESET_ALL}
- README.md
- docs/LESSON_GUIDE.md
    """
    print(info)

def main():
    """Əsas funksiya"""
    # Command line arguments
    parser = argparse.ArgumentParser(description='AI Database Lesson Examples')
    parser.add_argument('--example', '-e', type=int, choices=range(1, 8), 
                       help='Run specific example (1-7)')
    parser.add_argument('--simple', '-s', action='store_true',
                       help='Run simple examples (1-7) for beginners')
    parser.add_argument('--all', '-a', action='store_true', 
                       help='Run all simple examples sequentially (1-7)')
    parser.add_argument('--info', '-i', action='store_true',
                       help='Show project information')
    
    args = parser.parse_args()
    
    # Banner göstər
    print_banner()
    
    # Əgər command line argument varsa
    if args.info:
        show_info()
        return
    
    if args.example:
        if check_requirements():
            run_example(args.example)
        return
    
    if args.simple:
        if check_requirements():
            run_simple_examples()
        return
    
    if args.all:
        if check_requirements():
            run_all_examples()
        return
    
    # İnteraktiv menyu
    while True:
        try:
            choice = print_menu()
            
            if choice == '0':
                print(f"\n{Fore.GREEN}👋 Görüşənədək!{Style.RESET_ALL}")
                break
            elif choice == '8':
                if check_requirements():
                    run_simple_examples()
            elif choice == '9':
                if check_requirements():
                    run_all_examples()
            elif choice.isdigit() and 1 <= int(choice) <= 7:
                if check_requirements():
                    run_example(int(choice))
            else:
                print(f"{Fore.RED}❌ Yanlış seçim! Zəhmət olmasa 0-9 arası rəqəm daxil edin.{Style.RESET_ALL}")
        
        except KeyboardInterrupt:
            print(f"\n\n{Fore.YELLOW}👋 Proqram dayandırıldı!{Style.RESET_ALL}")
            break
        except Exception as e:
            print(f"{Fore.RED}❌ Xəta baş verdi: {e}{Style.RESET_ALL}")

if __name__ == "__main__":
    main()