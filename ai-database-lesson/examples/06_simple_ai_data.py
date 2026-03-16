"""
Nümunə 6: Sadə AI Data Pipeline
Bu nümunə ən sadə şəkildə AI üçün data pipeline və rate limiting göstərir
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.database import get_sqlite_session, Base
from colorama import init, Fore, Style
from sqlalchemy import Column, Integer, String, Text, Float, Boolean, DateTime
from datetime import datetime
import random

# Rəngli çıxış üçün
init()

def print_section(title: str):
    """Bölmə başlığı"""
    print(f"\n{Fore.CYAN}{'='*40}")
    print(f"{title}")
    print(f"{'='*40}{Style.RESET_ALL}")

# Sadə AI Request modeli
class AIRequest(Base):
    """Sadə AI sorğu modeli"""
    __tablename__ = 'ai_requests'
    
    id = Column(Integer, primary_key=True)
    user_name = Column(String(100), nullable=False)
    prompt = Column(Text, nullable=False)
    response = Column(Text)
    tokens_used = Column(Integer, default=0)
    cost = Column(Float, default=0.0)
    success = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __str__(self):
        return f"{self.user_name}: {self.prompt[:30]}... ({self.tokens_used} tokens)"

def setup_database():
    """Database hazırlığı"""
    session = get_sqlite_session()
    Base.metadata.create_all(bind=session.bind)
    session.close()

def create_ai_request(user_name, prompt):
    """AI sorğusu yaratma"""
    # Fake AI response
    response = f"Bu sualın cavabı: {prompt} haqqında ətraflı məlumat..."
    tokens = random.randint(50, 150)
    cost = tokens * 0.001
    
    return AIRequest(
        user_name=user_name,
        prompt=prompt,
        response=response,
        tokens_used=tokens,
        cost=cost
    )

def demonstrate_ai_pipeline():
    """AI pipeline nümunəsi"""
    print_section("AI DATA PİPELİNE")
    
    print(f"{Fore.GREEN}AI sorğuları yaradılır...{Style.RESET_ALL}")
    
    session = get_sqlite_session()
    
    try:
        # 3 sadə AI sorğusu
        requests = [
            create_ai_request("Əli", "Python necə öyrənilir?"),
            create_ai_request("Leyla", "Database nədir?"),
            create_ai_request("Rəşad", "AI necə işləyir?")
        ]
        
        for req in requests:
            session.add(req)
            print(f"   ✓ Sorğu: {req}")
        
        session.commit()
        print(f"   ✓ {len(requests)} sorğu saxlandı")
        
    except Exception as e:
        session.rollback()
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def demonstrate_rate_limiting():
    """Rate limiting nümunəsi"""
    print_section("RATE LİMİTİNG")
    
    print(f"{Fore.GREEN}İstifadəçi sorğu sayını yoxlayırıq...{Style.RESET_ALL}")
    
    session = get_sqlite_session()
    
    try:
        # Hər istifadəçinin sorğu sayını hesabla
        from sqlalchemy import func
        results = session.query(
            AIRequest.user_name,
            func.count(AIRequest.id).label('request_count'),
            func.sum(AIRequest.tokens_used).label('total_tokens'),
            func.sum(AIRequest.cost).label('total_cost')
        ).group_by(AIRequest.user_name).all()
        
        print(f"   📊 İstifadəçi statistikaları:")
        for result in results:
            status = "🚫 MƏHDUD" if result.request_count >= 3 else "✅ AKTIV"
            print(f"   {status} {result.user_name}: {result.request_count} sorğu, ${result.total_cost:.3f}")
        
    except Exception as e:
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def demonstrate_analytics():
    """Sadə analitika"""
    print_section("DATA ANALİTİKA")
    
    print(f"{Fore.GREEN}Ümumi statistika...{Style.RESET_ALL}")
    
    session = get_sqlite_session()
    
    try:
        from sqlalchemy import func
        
        # Ümumi statistika
        total_requests = session.query(AIRequest).count()
        total_tokens = session.query(func.sum(AIRequest.tokens_used)).scalar() or 0
        total_cost = session.query(func.sum(AIRequest.cost)).scalar() or 0.0
        
        print(f"   📈 Ümumi nəticələr:")
        print(f"     - Ümumi sorğu: {total_requests}")
        print(f"     - Ümumi token: {total_tokens}")
        print(f"     - Ümumi xərc: ${total_cost:.3f}")
        print(f"     - Orta token/sorğu: {total_tokens/total_requests if total_requests > 0 else 0:.1f}")
        
    except Exception as e:
        print(f"   ✗ Xəta: {e}")
    finally:
        session.close()

def main():
    """Əsas funksiya"""
    print(f"{Fore.YELLOW}{'*'*50}")
    print(f"AI DERSİ - SADƏ AI DATA PİPELİNE")
    print(f"{'*'*50}{Style.RESET_ALL}")
    
    # Database hazırla
    setup_database()
    
    # AI pipeline
    demonstrate_ai_pipeline()
    
    # Rate limiting
    demonstrate_rate_limiting()
    
    # Analytics
    demonstrate_analytics()
    
    print(f"\n{Fore.YELLOW}{'*'*50}")
    print(f"NÜMUNƏ TAMAMLANDI!")
    print(f"{'*'*50}{Style.RESET_ALL}")
    
    print(f"\n{Fore.BLUE}AI Data Pipeline konseptləri öyrəndiniz:")
    print(f"✓ AI sorğularının saxlanması")
    print(f"✓ Rate limiting (istifadəçi məhdudiyyətləri)")
    print(f"✓ Data analitika və statistika")
    print(f"\n{Fore.GREEN}Növbəti addım: Nümunə 7 - Tam demo{Style.RESET_ALL}")

if __name__ == "__main__":
    main()