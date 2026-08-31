# Agent Database for AI Travel Agent Recommender

AGENTS = [
    {
        "id": "agent_sophia",
        "name": "Sophia Chen",
        "title": "Luxury & Cultural Heritage Specialist",
        "specialties": ["Luxury", "Culture/History", "Culinary"],
        "regions": ["Asia", "Europe"],
        "languages": ["English", "Mandarin", "Japanese"],
        "rating": 4.9,
        "reviews_count": 142,
        "bio": "Specializes in high-end cultural experiences, bespoke culinary tours, and luxury accommodations across East Asia and Western Europe. Formerly an editor at Condé Nast Traveler.",
        "response_time": "Under 30 mins",
        "contact_email": "sophia.chen@aitravelagent.com",
        "experience_years": 12,
        "avatar_color": "#FF6B6B"
    },
    {
        "id": "agent_carlos",
        "name": "Carlos Gomez",
        "title": "Extreme Adventure & Eco-Tourism Guide",
        "specialties": ["Adventure", "Nature/Eco-tourism"],
        "regions": ["South America", "Central America"],
        "languages": ["English", "Spanish", "Portuguese"],
        "rating": 4.8,
        "reviews_count": 98,
        "bio": "Certified wilderness explorer with a passion for off-the-beaten-path trails, white-water rafting, and ecological reserves in Costa Rica, Peru, and Patagonia.",
        "response_time": "Under 1 hour",
        "contact_email": "carlos.gomez@aitravelagent.com",
        "experience_years": 8,
        "avatar_color": "#4D96FF"
    },
    {
        "id": "agent_fatima",
        "name": "Fatima Al-Sayed",
        "title": "Middle Eastern & Mediterranean Curator",
        "specialties": ["Culture/History", "Culinary", "Luxury"],
        "regions": ["Middle East", "Europe", "Africa"],
        "languages": ["English", "Arabic", "French"],
        "rating": 4.95,
        "reviews_count": 215,
        "bio": "Curates immersive historical journeys and local market culinary excursions in Egypt, Jordan, Morocco, Turkey, and southern Europe.",
        "response_time": "Under 2 hours",
        "contact_email": "fatima.alsayed@aitravelagent.com",
        "experience_years": 15,
        "avatar_color": "#FFD93D"
    },
    {
        "id": "agent_marcus",
        "name": "Marcus Vance",
        "title": "Budget Backpacker & Solo Travel Advisor",
        "specialties": ["Adventure", "Nightlife", "Eco-tourism"],
        "regions": ["Southeast Asia", "Eastern Europe", "South America"],
        "languages": ["English", "German"],
        "rating": 4.7,
        "reviews_count": 86,
        "bio": "Helps solo travelers plan budget-friendly, socially vibrant backpacking trips, suggesting hostels, public transport, and free walking tours.",
        "response_time": "Under 1 hour",
        "contact_email": "marcus.vance@aitravelagent.com",
        "experience_years": 6,
        "avatar_color": "#6BCB77"
    },
    {
        "id": "agent_chloe",
        "name": "Chloe Dupont",
        "title": "Leisure, Wellness & Beach Retreat Planner",
        "specialties": ["Beach/Relaxation", "Nature/Eco-tourism", "Luxury"],
        "regions": ["Caribbean", "Oceania", "Europe"],
        "languages": ["English", "French", "Italian"],
        "rating": 4.9,
        "reviews_count": 130,
        "bio": "Focuses on mindfulness retreats, luxury overwater villas, relaxing beach getaways, and spa resorts in Bora Bora, the Maldives, and Amalfi Coast.",
        "response_time": "Under 30 mins",
        "contact_email": "chloe.dupont@aitravelagent.com",
        "experience_years": 10,
        "avatar_color": "#B39DDB"
    }
]

def get_matching_agents(vibe: str, budget: str) -> list:
    """
    Finds and ranks the top travel agents matching the chosen vibe and budget.
    """
    matches = []
    for agent in AGENTS:
        score = 0
        # Check if agent's specialties match the vibe
        if vibe in agent["specialties"]:
            score += 3
        
        # Budget alignment logic
        if budget == "Backpacker" and "Adventure" in agent["specialties"]:
            score += 2
        elif budget == "Luxury" and "Luxury" in agent["specialties"]:
            score += 2
        elif budget == "Ultra-Luxury" and "Luxury" in agent["specialties"]:
            score += 3
        
        # Base score
        score += agent["rating"]
        
        matches.append((agent, score))
    
    # Sort matches by score descending
    matches.sort(key=lambda x: x[1], reverse=True)
    return [item[0] for item in matches[:3]]
