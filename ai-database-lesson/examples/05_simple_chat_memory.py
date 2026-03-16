"""
Nümunə 5: Sadə Chat Yaddaşı
Bu nümunə ən sadə şəkildə chat mesajlarının saxlanması və idarəsini göstərir
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.database import get_sqlite_session, Base
from colorama import init, Fore, Style
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

# Rəngli çıxış üçün
init()

def print_section(title: str):
    """Bölmə başlığı"""
    print(f"\n{Fore.CYAN}{'='*40}")
    print(f"{title}")
    print(f"{'='*40}{Style.RESET_ALL}")

# Sadə Chat modeli
class SimpleChat(Base):
    """Sadə chat modeli"""
    __tablename__ = 'simple_chats'
    
    id = Column(Integer, primary_key=True)
    user_name = Column(String(100), nullable=False)
    title = Column(String(200), default="Yeni Chat")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Mesajlarla əlaqə
    messages = relationship("SimpleChatMessage", back_populates="chat")
    
    def __str__(self):
        return f"Chat: {self.title} ({self.user_name})"

class SimpleChatMessage(Base):
    """Sadə chat mesajı modeli"""
    __tablename__ = 'simple_chat_messages'
    
    id = Column(Integer, primary_key=True)
    chat_id = Column(Integer, ForeignKey('simple_chats.id'))
    role = Column(String(20), nullable=False)  # user, assistant
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Chat ilə əlaqə
    chat = relationship("SimpleChat", back_populates="messages")
    
    def __str__(self):
        return f"{self.role}: {self.content[:30]}..."

def setup_database():
    """Database hazırlığı"""
    session = get_sqlite_session()
    Base.metadata.create_all(bind=session.bind)
    session.close()

def demonstrate_chat_creation():
    """Chat yaratma nümunəsi"""
    print_section("CHAT YARATMA")
    
    print(f"{Fore.GREEN}Yeni chat yaradılır...{Style.RESET_ALL}")
    
    session = get_sqlite_session()
    
    try:
        chat = SimpleChat(user_name="Əli Məmmədov", title="AI ilə söhbət")
        session.add(chat)
        session.commit()
        
        print(f"   ✓ Chat yaradıldı: {chat}")
        print(f"   ✓ Chat ID: {chat.id}")
        
        return chat.id
        
    except Exception as e:
        session.rollback()
        print(f"   ✗ Xəta: {e}")
        return None
    finally:
        session.close()

def demonstrate_message_adding(chat_id):
    """Mesaj əlavə etmə nümunəsi"""
    print_section("MESAJ ƏLAVƏ ETMƏ")
    
    print(f"{Fore.GREEN}Chat-a mesajlar əlavə edilir...{Style.RESET_ALL}")
    
    session = get_sqlite_session()
    
    try:
        # Sadə mesajlar
        msg1 = SimpleChatMessage(chat_id=chat_id, role="user", content="Salam! Python öyrənmək istəyirəm")
        msg2 = SimpleChatMessage(chat_id=chat_id, role="assistant", content="Salam! Python öyrənmək çox yaxşı fikirdir. Gəlin başlayaq!")
        msg3 = SimpleChatMessage(chat_id=chat_id, role="user", content="Dəyişənlər necə işləyir?")
        msg4 = SimpleChatMessage(chat_id=chat_id, role="assistant", content="Python-da dəyişənlər sadədir: x = 5 yazırsınız.")
        
        session.add_all([msg1, msg2, msg3, msg4])
        session.commit()
        print(f"   ✓ 4 mesaj əlavə edildi")
        
    except Exception as e:
        session.rollback()
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def demonstrate_chat_history(chat_id):
    """Chat tarixçəsi nümunəsi"""
    print_section("CHAT TARİXÇƏSİ")
    
    print(f"{Fore.GREEN}Chat tarixçəsi oxunur...{Style.RESET_ALL}")
    
    session = get_sqlite_session()
    
    try:
        # Chat məlumatı
        chat = session.query(SimpleChat).filter(SimpleChat.id == chat_id).first()
        print(f"   📱 {chat}")
        
        # Bütün mesajlar
        messages = session.query(SimpleChatMessage).filter(
            SimpleChatMessage.chat_id == chat_id
        ).order_by(SimpleChatMessage.created_at).all()
        
        print(f"\n   💬 Mesajlar ({len(messages)} ədəd):")
        for i, msg in enumerate(messages, 1):
            print(f"   {i}. {msg.role.upper()}: {msg.content}")
        
    except Exception as e:
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def demonstrate_memory_management(chat_id):
    """Yaddaş idarəetməsi nümunəsi"""
    print_section("YADDAŞ İDARƏETMƏSİ")
    
    print(f"{Fore.GREEN}Son mesajları seçmə (yaddaş optimallaşdırması)...{Style.RESET_ALL}")
    
    session = get_sqlite_session()
    
    try:
        # Son 3 mesajı göstər (context window)
        recent_messages = session.query(SimpleChatMessage).filter(
            SimpleChatMessage.chat_id == chat_id
        ).order_by(SimpleChatMessage.created_at.desc()).limit(3).all()
        
        print(f"   🧠 Son 3 mesaj (yaddaş optimallaşdırması):")
        for msg in reversed(recent_messages):
            print(f"   - {msg.role.upper()}: {msg.content}")
        
        # Statistika
        total_messages = session.query(SimpleChatMessage).filter(
            SimpleChatMessage.chat_id == chat_id
        ).count()
        
        print(f"\n   📊 Statistika:")
        print(f"     - Ümumi mesaj: {total_messages}")
        print(f"     - Yaddaşda saxlanılan: 3")
        print(f"     - Yaddaş istifadəsi: 3/{total_messages}")
        
    except Exception as e:
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def demonstrate_message_search(chat_id):
    """Mesaj axtarışı nümunəsi"""
    print_section("MESAJ AXTARIŞI")
    
    print(f"{Fore.GREEN}Mesajlarda axtarış...{Style.RESET_ALL}")
    
    session = get_sqlite_session()
    
    try:
        # "Python" sözünü axtarırıq
        search_term = "Python"
        results = session.query(SimpleChatMessage).filter(
            SimpleChatMessage.chat_id == chat_id,
            SimpleChatMessage.content.contains(search_term)
        ).all()
        
        print(f"   🔍 '{search_term}' axtarışı nəticəsi:")
        print(f"   ✓ {len(results)} mesaj tapıldı")
        
        for result in results:
            print(f"   - {result.role.upper()}: {result.content}")
        
    except Exception as e:
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def main():
    """Əsas funksiya"""
    print(f"{Fore.YELLOW}{'*'*50}")
    print(f"AI DERSİ - SADƏ CHAT YADDAŞI")
    print(f"{'*'*50}{Style.RESET_ALL}")
    
    # Database hazırla
    setup_database()
    
    # Chat yaratma
    chat_id = demonstrate_chat_creation()
    
    if chat_id:
        # Mesaj əlavə etmə
        demonstrate_message_adding(chat_id)
        
        # Chat tarixçəsi
        demonstrate_chat_history(chat_id)
        
        # Yaddaş idarəetməsi
        demonstrate_memory_management(chat_id)
        
        # Mesaj axtarışı
        demonstrate_message_search(chat_id)
    
    print(f"\n{Fore.YELLOW}{'*'*50}")
    print(f"NÜMUNƏ TAMAMLANDI!")
    print(f"{'*'*50}{Style.RESET_ALL}")
    
    print(f"\n{Fore.BLUE}Chat yaddaşı konseptləri öyrəndiniz:")
    print(f"✓ Chat və mesaj modelləri")
    print(f"✓ Mesaj tarixçəsi saxlama")
    print(f"✓ Yaddaş optimallaşdırması")
    print(f"✓ Mesaj axtarışı")
    print(f"\n{Fore.GREEN}Növbəti addım: Nümunə 6 - Sadə AI pipeline{Style.RESET_ALL}")

if __name__ == "__main__":
    main()