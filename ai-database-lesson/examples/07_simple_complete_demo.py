"""
Nümunə 7: Sadə Tam Demo
Bu nümunə bütün öyrənilən mövzuları sadə bir AI chatbot-da birləşdirir
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.database import get_sqlite_session, Base
from colorama import init, Fore, Style
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, Float, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
import random

# Rəngli çıxış üçün
init()

def print_section(title: str):
    """Bölmə başlığı"""
    print(f"\n{Fore.CYAN}{'='*50}")
    print(f"{title}")
    print(f"{'='*50}{Style.RESET_ALL}")

# Sadə modellər
class DemoUser(Base):
    """Demo istifadəçi modeli"""
    __tablename__ = 'demo_users'
    
    id = Column(Integer, primary_key=True)
    username = Column(String(100), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __str__(self):
        return f"{self.username} ({self.email})"

class DemoChat(Base):
    """Demo chat modeli"""
    __tablename__ = 'demo_chats'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('demo_users.id'))
    title = Column(String(200), default="AI Chat")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __str__(self):
        return f"Chat: {self.title}"

class DemoMessage(Base):
    """Demo mesaj modeli"""
    __tablename__ = 'demo_messages'
    
    id = Column(Integer, primary_key=True)
    chat_id = Column(Integer, ForeignKey('demo_chats.id'))
    role = Column(String(20), nullable=False)  # user, assistant
    content = Column(Text, nullable=False)
    tokens = Column(Integer, default=0)
    cost = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __str__(self):
        return f"{self.role}: {self.content[:30]}..."

def setup_database():
    """Database hazırlığı"""
    session = get_sqlite_session()
    Base.metadata.create_all(bind=session.bind)
    session.close()

def create_demo_user():
    """Demo istifadəçi yaratma"""
    print_section("1. İSTİFADƏÇİ YARATMA")
    
    session = get_sqlite_session()
    
    try:
        user = DemoUser(username="demo_user", email="demo@example.com")
        session.add(user)
        session.commit()
        
        print(f"   ✓ İstifadəçi yaradıldı: {user}")
        return user.id
        
    except Exception as e:
        session.rollback()
        print(f"   ✗ Xəta: {e}")
        return 1  # Mövcud istifadəçi ID-si
    finally:
        session.close()

def create_demo_chat(user_id):
    """Demo chat yaratma"""
    print_section("2. CHAT YARATMA")
    
    session = get_sqlite_session()
    
    try:
        chat = DemoChat(user_id=user_id, title="AI ilə Söhbət")
        session.add(chat)
        session.commit()
        
        print(f"   ✓ Chat yaradıldı: {chat}")
        return chat.id
        
    except Exception as e:
        session.rollback()
        print(f"   ✗ Xəta: {e}")
        return 1  # Mövcud chat ID-si
    finally:
        session.close()

def simulate_conversation(chat_id):
    """AI söhbəti simulyasiyası"""
    print_section("3. AI SÖHBƏT SİMULYASİYASI")
    
    session = get_sqlite_session()
    
    try:
        # Sadə söhbət mesajları
        messages = [
            ("user", "Salam! AI necə işləyir?", 15, 0.015),
            ("assistant", "Salam! AI maşın öyrənməsi ilə işləyir.", 25, 0.025),
            ("user", "Database nə üçün lazımdır?", 12, 0.012),
            ("assistant", "Database məlumatları saxlamaq və idarə etmək üçün lazımdır.", 35, 0.035),
            ("user", "Python öyrənmək çətindir?", 10, 0.010),
            ("assistant", "Xeyr, Python başlanğıc üçün çox sadə proqramlaşdırma dilidir.", 40, 0.040),
            ("user", "Təşəkkür edirəm!", 8, 0.008)
        ]
        
        print(f"   💬 {len(messages)} mesaj yaradılır...")
        
        for role, content, tokens, cost in messages:
            message = DemoMessage(
                chat_id=chat_id,
                role=role,
                content=content,
                tokens=tokens,
                cost=cost
            )
            session.add(message)
            print(f"     {role}: {content}")
        
        session.commit()
        print(f"   ✓ Söhbət tamamlandı")
        
    except Exception as e:
        session.rollback()
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def show_memory_management(chat_id):
    """Yaddaş idarəetməsi nümunəsi"""
    print_section("4. YADDAŞ İDARƏETMƏSİ")
    
    session = get_sqlite_session()
    
    try:
        # Son 3 mesajı göstər (context window)
        messages = session.query(DemoMessage).filter(
            DemoMessage.chat_id == chat_id
        ).order_by(DemoMessage.created_at.desc()).limit(3).all()
        
        print(f"   🧠 Context Window (son 3 mesaj):")
        for msg in reversed(messages):
            print(f"     {msg.role}: {msg.content}")
        
        print(f"   ✓ Yaddaş optimallaşdırıldı")
        
    except Exception as e:
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def show_analytics():
    """Analitika göstər"""
    print_section("5. ANALİTİKA")
    
    session = get_sqlite_session()
    
    try:
        from sqlalchemy import func
        
        # Statistika
        user_count = session.query(DemoUser).count()
        chat_count = session.query(DemoChat).count()
        message_count = session.query(DemoMessage).count()
        total_tokens = session.query(func.sum(DemoMessage.tokens)).scalar() or 0
        total_cost = session.query(func.sum(DemoMessage.cost)).scalar() or 0.0
        
        print(f"   📊 Sistem Statistikası:")
        print(f"     - İstifadəçilər: {user_count}")
        print(f"     - Chatlar: {chat_count}")
        print(f"     - Mesajlar: {message_count}")
        print(f"     - Token istifadəsi: {total_tokens}")
        print(f"     - Ümumi xərc: ${total_cost:.3f}")
        
    except Exception as e:
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def main():
    """Əsas funksiya"""
    print(f"{Fore.YELLOW}{'*'*60}")
    print(f"AI DERSİ - SADƏ TAM DEMO")
    print(f"Bütün mövzuları birləşdirən praktiki nümunə")
    print(f"{'*'*60}{Style.RESET_ALL}")
    
    # Database hazırla
    setup_database()
    
    # Demo addımları
    user_id = create_demo_user()
    chat_id = create_demo_chat(user_id)
    simulate_conversation(chat_id)
    show_memory_management(chat_id)
    show_analytics()
    
    print(f"\n{Fore.YELLOW}{'*'*60}")
    print(f"TAM DEMO TAMAMLANDI!")
    print(f"{'*'*60}{Style.RESET_ALL}")
    
    print(f"\n{Fore.BLUE}🏆 Demo tamamlandı! Siz öyrəndiniz:")
    print(f"     ✅ Database modelləri yaratmaq")
    print(f"     ✅ CRUD əməliyyatları")
    print(f"     ✅ Tranzaksiya idarəetməsi")
    print(f"     ✅ Chat yaddaşı idarəetməsi")
    print(f"     ✅ Data analitika")
    print(f"     ✅ AI pipeline əsasları")
    
    print(f"\n{Fore.GREEN}🎉 Təbriklər! Siz AI Database dərsini tamamladınız!")
    print(f"İndi real layihələrdə bu bilikləri istifadə edə bilərsiniz.{Style.RESET_ALL}")

if __name__ == "__main__":
    main()